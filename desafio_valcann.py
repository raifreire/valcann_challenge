import os
import shutil
import logging
from datetime import datetime, timedelta

def configure_logging(log_file):
    """Configura o logger para salvar logs em um arquivo."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(message)s',
        filename=log_file,
        filemode='w'
    )
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    formatter = logging.Formatter('%(asctime)s - %(message)s')
    console_handler.setFormatter(formatter)
    logging.getLogger('').addHandler(console_handler)

def list_and_log_files(source_path, log_path):
    """
    Lista arquivos em um diretório, loga as informações e retorna a lista de arquivos.

    Args:
        source_path (str): O caminho do diretório a ser listado.
        log_path (str): O caminho do arquivo de log.
    """
    configure_logging(log_path)
    logging.info("--- Iniciando a listagem de arquivos ---")
    
    files_to_process = []
    
    try:
        for filename in os.listdir(source_path):
            file_path = os.path.join(source_path, filename)
            if os.path.isfile(file_path):
                file_stats = os.stat(file_path)
                
                creation_time = datetime.fromtimestamp(file_stats.st_ctime)
                modification_time = datetime.fromtimestamp(file_stats.st_mtime)
                file_size = file_stats.st_size
                
                file_info = {
                    'name': filename,
                    'size': file_size,
                    'creation_date': creation_time,
                    'modification_date': modification_time,
                    'full_path': file_path
                }
                
                logging.info(f"Arquivo: {file_info['name']}, Tamanho: {file_info['size']} bytes, "
                             f"Criação: {file_info['creation_date'].strftime('%Y-%m-%d %H:%M:%S')}, "
                             f"Modificação: {file_info['modification_date'].strftime('%Y-%m-%d %H:%M:%S')}")
                
                files_to_process.append(file_info)

    except FileNotFoundError:
        logging.error(f"Erro: O diretório '{source_path}' não foi encontrado.")
        return None
    
    logging.info("--- Listagem de arquivos finalizada ---")
    return files_to_process

def process_and_move_files(files_to_process, source_path, destination_path, days_threshold=3, log_path=None):
    """
    Processa a lista de arquivos, copia os recentes e remove os antigos.

    Args:
        files_to_process (list): Lista de dicionários com informações dos arquivos.
        source_path (str): O caminho de origem dos arquivos.
        destination_path (str): O caminho de destino para a cópia.
        days_threshold (int): O limite de dias para considerar um arquivo "recente".
        log_path (str): O caminho do arquivo de log para a segunda etapa.
    """
    if not files_to_process:
        print("Não há arquivos para processar.")
        return

    if log_path:
        configure_logging(log_path)
    
    logging.info("--- Iniciando o processamento e a cópia de arquivos ---")
    
    cutoff_date = datetime.now() - timedelta(days=days_threshold)
    
    try:
        if not os.path.exists(destination_path):
            os.makedirs(destination_path)

        for file_info in files_to_process:
            creation_date = file_info['creation_date']
            file_path = file_info['full_path']
            
            if creation_date <= cutoff_date:
                # 3 - Remover arquivos com data de criação superior a 3 dias
                try:
                    os.remove(file_path)
                    logging.info(f"Removido: {file_info['name']}")
                except Exception as e:
                    logging.error(f"Erro ao remover {file_info['name']}: {e}")
            else:
                # 4 - Copiar arquivos com data de criação menor ou igual a 3 dias
                destination_file_path = os.path.join(destination_path, file_info['name'])
                try:
                    shutil.copy2(file_path, destination_file_path)
                    logging.info(f"Copiado: {file_info['name']} para {destination_path}")
                except Exception as e:
                    logging.error(f"Erro ao copiar {file_info['name']}: {e}")

    except Exception as e:
        logging.error(f"Um erro inesperado ocorreu durante o processamento: {e}")
    
    logging.info("--- Processamento e cópia de arquivos finalizados ---")

def main():
    """
    Função principal que orquestra todas as ações.
    """
    source_dir = "/home/empresa/backupsFrom"
    dest_dir = "/home/empresa/backupsTo"
    
    log_file_list = "/home/empresa/backupsFrom.log"
    log_file_process = "/home/empresa/backupsTo.log"
    
    # 1 e 2 - Listar e logar os arquivos na pasta de origem
    files = list_and_log_files(source_dir, log_file_list)
    
    if files:
        # 3, 4 e 5 - Processar, copiar e remover os arquivos e logar a segunda etapa
        process_and_move_files(files, source_dir, dest_dir, log_path=log_file_process)

if __name__ == "__main__":
    main()
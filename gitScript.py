import os
import subprocess as sp
import sys

repo_dir = os.getcwd()  # asegurar directorio del repo

agregarArchivos = len(sys.argv) > 1

if os.path.isdir(os.path.join(repo_dir, '.git')):
    if agregarArchivos:
        archivo = sys.argv[1]
        sp.run(['git', 'add', archivo], check=True, cwd=repo_dir)
        commit = input("Ingrese el mensaje del commit: ")
        sp.run(['git', 'commit', '-m', commit], check=True, cwd=repo_dir)
        sp.run(['git', 'push', '-u', 'origin', 'main'], check=True, cwd=repo_dir)
    else:
        print("Agregue el archivo a commitear como argumento")
else:
    sp.run(['git', 'init'], check=True, cwd=repo_dir)
    sp.run(['git', 'add', '.'], check=True, cwd=repo_dir)
    commit = input("Ingrese el mensaje del commit inicial: ")
    sp.run(['git', 'commit', '-m', commit], check=True, cwd=repo_dir)
    sp.run(['git', 'branch', '-M', 'main'], check=True, cwd=repo_dir)
    repositorio = input("Ingrese la URL del repositorio remoto: ")
    sp.run(['git', 'remote', 'add', 'origin', repositorio], check=True, cwd=repo_dir)
    sp.run(['git', 'push', '-u', 'origin', 'main'], check=True, cwd=repo_dir)
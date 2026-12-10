# Calculadora con Git

Calculadora muy sencilla en Python para practicar el control de versiones con Git y GitHub: ramas, commits y pull requests.

## Archivo

`DemoGit/demo.py` tiene las funciones sumar, restar, multiplicar, dividir y potencia.

Para correrla:

```
python DemoGit/demo.py
```

## Pasos para agregar una función nueva con una rama

```
# 1. Actualizar main
git checkout main
git pull

# 2. Crear la rama
git checkout -b potencia

# 3. Editar DemoGit/demo.py y probar
python DemoGit/demo.py

# 4. Revisar y guardar el cambio
git status
git diff
git add DemoGit/demo.py
git commit -m "Agrega función potencia"

# 5. Subir la rama
git push -u origin potencia

# 6. En GitHub: Pull request > Merge

# 7. Volver a main y borrar la rama local
git checkout main
git pull
git branch -d potencia
```

Cristian Jair Martínez Flores

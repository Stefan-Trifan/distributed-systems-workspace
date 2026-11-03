# Práctica Docker

## 1. Preparación de Docker

```bash
# Abrir cuenta en hub.docker.com
# En https://hub.docker.com/, ir a Account Setting / Personal Access Tokens.
# Generar un token y copiarlo.

# Instala docker
sudo dnf install -y docker

# Arranca docker ahora, y hace que siempre se lance el servicio
sudo systemctl enable --now docker

# Prueba básica
sudo docker run hello-world
```

## 2. Crear un Docker de Apache, subirlo y bajarlo

### Listar imágenes locales

```bash
sudo docker images
```

### Bajar una imagen base

```bash
sudo docker pull ubuntu:24.04
sudo docker images
```

### Crear carpeta de trabajo

```bash
mkdir pruebaDocker
cd pruebaDocker
```

### `index.html`

```html
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Práctica Docker</title>
</head>
<body>
  <h1>Hola desde Docker</h1>
  <p>Mi primer servidor Apache dentro de un contenedor.</p>
</body>
</html>
```

### `Dockerfile`

```dockerfile
FROM ubuntu:24.04

RUN apt-get update && \
    apt-get install -y --no-install-recommends apache2 && \
    rm -rf /var/lib/apt/lists/*

COPY index.html /var/www/html/

EXPOSE 80

CMD ["apachectl", "-D", "FOREGROUND"]
```

El `FOREGROUND` hace que Apache quede en primer plano, porque si acaba el proceso principal, el contenedor muere.

### Construir la imagen

```bash
sudo docker build -t apache-local:1.0 .
```

El punto final significa que Docker debe coger el `Dockerfile` y demás archivos del directorio actual.

### Lanzar el contenedor

```bash
sudo docker run -d --name mi-web -p 8080:80/tcp apache-local:1.0
```

`-d` hace que el contenedor siga funcionando en segundo plano mientras viva su proceso principal.

### Ver contenedores funcionando

```bash
sudo docker ps
```

### Parar contenedor

```bash
sudo docker stop mi-web
```

### Ver también los contenedores detenidos

```bash
sudo docker ps -a
```

### Volver a arrancar el contenedor

```bash
sudo docker start mi-web
```

## 3. Entrar en el contenedor y modificar la página

```bash
sudo docker exec -it mi-web bash
```

Una vez dentro:

```bash
cat > /var/www/html/index.html <<'EOF'
<!DOCTYPE html>
<html lang="es">
<head><meta charset="UTF-8"><title>Version 2</title></head>
<body><h1>Pagina modificada dentro del contenedor</h1></body>
</html>
EOF
```

Salir:

```bash
exit
```

Crear una nueva imagen a partir del estado actual del contenedor:

```bash
sudo docker commit mi-web apache-local:2.0
```

## 4. Borrar el contenedor

Primero parándolo:

```bash
sudo docker stop mi-web
sudo docker rm mi-web
```

O forzando el borrado aunque esté ejecutándose:

```bash
sudo docker rm -f mi-web
```

## 5. Subir la imagen a Docker Hub

Primero iniciar sesión:

```bash
sudo docker login
```

Asignarle un nombre compatible con Docker Hub:

```bash
sudo docker tag apache-local:2.0 [usuario_en_docker_hub]/apache:2.0
```

Subirla:

```bash
sudo docker push [usuario_en_docker_hub]/apache:2.0
```

Por ejemplo, si tu usuario fuese `stevetrifan`:

```bash
sudo docker tag apache-local:2.0 stevetrifan/apache:2.0
sudo docker push stevetrifan/apache:2.0
```

## 6. Borrar la imagen local y volver a descargarla

```bash
sudo docker image rm [usuario_en_docker_hub]/apache:2.0
```

```bash
sudo docker pull [usuario_en_docker_hub]/apache:2.0
```

Crear un contenedor usando la imagen descargada:

```bash
sudo docker run -d --name mi-web-descargado -p 8080:80 "$DOCKERHUB_USER/apache:2.0"
```

Probar Apache:

```bash
curl http://localhost:8080
```

## 7. Crear un servidor Python

Volver al directorio anterior:

```bash
cd ..
```

Crear carpeta:

```bash
mkdir pruebaPython
cd pruebaPython
```

### `holamundo.py`

```python
from time import sleep

print("Hola Mundo")
sleep(10)
```

### `Dockerfile`

```dockerfile
FROM python:3.13

COPY holamundo.py /home/

CMD ["python3", "-u", "/home/holamundo.py"]
```

Construir la imagen:

```bash
sudo docker build -t holamundo:1.0 .
```

Lanzar el contenedor:

```bash
sudo docker run --name mi-holamundo holamundo:1.0
```

## 8. Subir también la imagen Python a Docker Hub

```bash
sudo docker tag holamundo:1.0 [usuario_en_docker_hub]/holamundo:1.0
```

```bash
sudo docker push [usuario_en_docker_hub]/holamundo:1.0
```

## 9. Limpiar imágenes no utilizadas

```bash
sudo docker image prune -a
```

## EXTRA

Arrancar un contenedor directamente con Bash y eliminarlo al salir:

```bash
sudo docker run -it --rm --name mi-web2 apache-local:1.0 bash
```

En este caso **no arranca Apache**, porque estás sustituyendo el comando principal de la imagen por `bash`.

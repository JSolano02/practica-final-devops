# Práctica Final DevOps

**Joan Solano — 2024-2198** | Electiva II

Aplicación web Hola Mundo con Flask, pruebas unitarias, Docker y un pipeline CI/CD con GitHub Actions, Docker Hub y Render.

## Ejecutar localmente con Docker

Con Docker Desktop abierto y desde la carpeta del proyecto:

```powershell
docker build -t practica-final-devops:latest .
docker run --rm practica-final-devops:latest python -m unittest discover -s tests -v
docker run -d --name practica-final-devops -p 8081:8080 practica-final-devops:latest
```

Abrir http://localhost:8081/ y http://localhost:8081/health.

## Configuración inicial de producción

1. Crear un repositorio público nuevo en GitHub, sin archivos iniciales. No hacer push hasta configurar los secretos.
2. Crear un repositorio público `practica-final-devops` en Docker Hub. Iniciar sesión en Docker con un token con permisos de lectura y escritura y publicar la imagen inicial:

```powershell
docker login -u joans02
docker tag practica-final-devops:latest joans02/practica-final-devops:latest
docker push joans02/practica-final-devops:latest
```

3. Crear un servicio web de Render basado en la imagen existente `docker.io/joans02/practica-final-devops:latest`, elegir el plan gratuito si está disponible y configurar `/health` como ruta de comprobación. Guardar el ID del nuevo servicio.
4. En GitHub, configurar los cuatro Repository secrets en Settings > Secrets and variables > Actions: `DOCKERHUB_USERNAME`, `DOCKERHUB_TOKEN`, `RENDER_API_KEY`, `RENDER_SERVICE_ID`. Usar los valores correspondientes al nuevo servicio; no introducirlos en el código. El token Docker requiere lectura y escritura; la clave Render debe permitir consultar y ejecutar despliegues.
5. Publicar en la rama `main`. El workflow instala dependencias, ejecuta las pruebas, construye y publica la imagen (latest y SHA), solicita a Render el despliegue de la imagen por digest y comprueba el estado `live`.
6. Revisar los tres trabajos de Actions y abrir la URL pública del servicio y `/health`.

## Entrega

Entregar la URL real del repositorio público y la URL real de la aplicación desplegada. No se incluyen enlaces de producción ficticios ni credenciales.

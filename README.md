# Manual de Instalacion de Software

## Sistema de Apoyo para la Deteccion de Lesiones Traumatologicas

Este manual proporciona instrucciones detalladas para la instalacion del sistema sis_xray. Siga los pasos a continuacion segun su entorno y plataforma para completar la instalacion correctamente.

> **IMPORTANTE**: Este proyecto no pretende reemplazar la opinion medica, sino ser un apoyo o un estudio complementario dentro de los diagnosticos.

---

## Requisitos Previos

### Requisitos del Sistema

Asegurese de que su sistema cumpla con los siguientes requisitos minimos para evitar posibles problemas durante la instalacion:

**Para el desarrollo y despliegue de microservicios:**
- Sistema Operativo: Windows 10/11, macOS 10.15+, Linux (Ubuntu 20.04+, Fedora, CentOS)
- Espacio en Disco: 10 GB minimo (20 GB recomendado)
- Memoria RAM: 8 GB minimo (16 GB recomendado)
- Procesador: 2.0 GHz o superior

**Para el servicio de Machine Learning (API):**
- Sistema Operativo: Linux (Ubuntu 22.04 recomendado)
- Espacio en Disco: 20 GB minimo
- Memoria RAM: 16 GB minimo
- GPU: NVIDIA con soporte CUDA 11.8 (recomendado para produccion)
- Procesador: 4 nucleos o mas

**Para la aplicacion movil Flutter:**
- Sistema Operativo: Windows 10/11, macOS 10.15+, Linux
- Espacio en Disco: 5 GB
- Memoria RAM: 4 GB minimo

### Dependencias Necesarias

Algunas dependencias que se deben instalar previamente:

**Herramientas de desarrollo:**
- Node.js v16.0.0 o superior
- Python 3.10
- Flutter SDK 3.9.2 o superior
- Git

**Bases de datos:**
- PostgreSQL 14 o superior (para api_med y mfa_api)
- MongoDB 6.0 o superior (para api_graph)

**Servicios externos:**
- Docker y Docker Compose (para despliegue con contenedores)
- NVIDIA Container Toolkit (para el servicio de ML con GPU)
- Cuenta de Twilio (para recuperacion de contrasena via WhatsApp)

**Opcional:**
- Google Colab (para entrenamiento de modelos ML)
- Cloudflare Tunnel (para tunelizacion del servicio ML)

---

## Arquitectura del Sistema

El sistema sis_xray utiliza una arquitectura de microservicios:

1. **sis_xray** (Flutter) - Aplicacion movil principal
2. **api_med** (Express.js + PostgreSQL) - API REST para gestion medica
3. **api_graph** (GraphQL + MongoDB) - API para gestion de imagenes radiograficas
4. **mfa_api** (Express.js + PostgreSQL) - Servicio de autenticacion de dos factores
5. **wha_recovery** (Express.js) - Servicio de recuperacion de contrasena via WhatsApp
6. **API** (FastAPI + TensorFlow) - Servicio de analisis de imagenes con Machine Learning

---

## Instalacion

### 1. Instalacion de Dependencias Base

#### En Windows

1. **Instalar Node.js:**
   - Descargue el instalador desde [nodejs.org](https://nodejs.org/)
   - Ejecute el instalador y siga las instrucciones
   - Verifique la instalacion:
     ```powershell
     node --version
     npm --version
     ```

2. **Instalar Python 3.10:**
   - Descargue desde [python.org](https://www.python.org/downloads/)
   - Durante la instalacion, marque "Add Python to PATH"
   - Verifique la instalacion:
     ```powershell
     python --version
     pip --version
     ```

3. **Instalar Flutter:**
   - Descargue Flutter SDK desde [flutter.dev](https://flutter.dev/docs/get-started/install/windows)
   - Extraiga el archivo en C:\src\flutter
   - Agregue C:\src\flutter\bin a las variables de entorno PATH
   - Verifique la instalacion:
     ```powershell
     flutter doctor
     ```

4. **Instalar PostgreSQL:**
   - Descargue desde [postgresql.org](https://www.postgresql.org/download/windows/)
   - Ejecute el instalador y configure la contrasena del usuario postgres
   - Anote el puerto (por defecto 5432)

5. **Instalar MongoDB:**
   - Descargue desde [mongodb.com](https://www.mongodb.com/try/download/community)
   - Ejecute el instalador y siga las instrucciones
   - Inicie el servicio MongoDB

6. **Instalar Git:**
   - Descargue desde [git-scm.com](https://git-scm.com/download/win)
   - Ejecute el instalador con las opciones por defecto

#### En Linux (Ubuntu/Debian)

1. **Actualizar el sistema:**
   ```bash
   sudo apt-get update
   sudo apt-get upgrade -y
   ```

2. **Instalar Node.js:**
   ```bash
   curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
   sudo apt-get install -y nodejs
   node --version
   npm --version
   ```

3. **Instalar Python 3.10:**
   ```bash
   sudo apt-get install -y python3.10 python3-pip
   python3 --version
   pip3 --version
   ```

4. **Instalar Flutter:**
   ```bash
   sudo snap install flutter --classic
   flutter doctor
   ```

5. **Instalar PostgreSQL:**
   ```bash
   sudo apt-get install -y postgresql postgresql-contrib
   sudo systemctl start postgresql
   sudo systemctl enable postgresql
   ```

6. **Instalar MongoDB:**
   ```bash
   wget -qO - https://www.mongodb.org/static/pgp/server-6.0.asc | sudo apt-key add -
   echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu jammy/mongodb-org/6.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-6.0.list
   sudo apt-get update
   sudo apt-get install -y mongodb-org
   sudo systemctl start mongod
   sudo systemctl enable mongod
   ```

7. **Instalar Git:**
   ```bash
   sudo apt-get install -y git
   ```

#### En macOS

1. **Instalar Homebrew (si no esta instalado):**
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```

2. **Instalar Node.js:**
   ```bash
   brew install node
   node --version
   npm --version
   ```

3. **Instalar Python 3.10:**
   ```bash
   brew install python@3.10
   python3 --version
   pip3 --version
   ```

4. **Instalar Flutter:**
   ```bash
   brew install --cask flutter
   flutter doctor
   ```

5. **Instalar PostgreSQL:**
   ```bash
   brew install postgresql@14
   brew services start postgresql@14
   ```

6. **Instalar MongoDB:**
   ```bash
   brew tap mongodb/brew
   brew install mongodb-community@6.0
   brew services start mongodb-community@6.0
   ```

---

### 2. Clonar el Repositorio

```bash
git clone <URL_DEL_REPOSITORIO> x_ray_sis
cd x_ray_sis
```

---

### 3. Configuracion de Bases de Datos

#### Configurar PostgreSQL

1. **Acceder a PostgreSQL:**
   
   En Linux/macOS:
   ```bash
   sudo -u postgres psql
   ```
   
   En Windows:
   ```powershell
   psql -U postgres
   ```

2. **Crear bases de datos:**
   ```sql
   CREATE DATABASE xray_medical;
   CREATE DATABASE xray_mfa;
   ```

3. **Crear usuario (opcional):**
   ```sql
   CREATE USER xray_user WITH PASSWORD 'tu_contrasena_segura';
   GRANT ALL PRIVILEGES ON DATABASE xray_medical TO xray_user;
   GRANT ALL PRIVILEGES ON DATABASE xray_mfa TO xray_user;
   ```

4. **Salir de PostgreSQL:**
   ```sql
   \q
   ```

#### Configurar MongoDB

1. **Acceder a MongoDB:**
   ```bash
   mongosh
   ```

2. **Crear base de datos:**
   ```javascript
   use xray_images
   ```

3. **Crear usuario (opcional):**
   ```javascript
   db.createUser({
     user: "xray_user",
     pwd: "tu_contrasena_segura",
     roles: [{ role: "readWrite", db: "xray_images" }]
   })
   ```

4. **Salir de MongoDB:**
   ```javascript
   exit
   ```

---

### 4. Instalacion de Microservicios

#### 4.1. API REST (api_med)

1. **Navegar al directorio:**
   ```bash
   cd rest/api_med
   ```

2. **Instalar dependencias:**
   ```bash
   npm install
   ```

3. **Configurar variables de entorno:**
   
   Cree un archivo `.env` en el directorio `rest/api_med/`:
   ```env
   PORT=3000
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=xray_medical
   DB_USER=postgres
   DB_PASSWORD=tu_contrasena
   JWT_SECRET=tu_clave_secreta_jwt
   ```

4. **Iniciar el servicio:**
   
   Modo desarrollo:
   ```bash
   npm run dev
   ```
   
   Modo produccion:
   ```bash
   npm start
   ```

#### 4.2. API GraphQL (api_graph)

1. **Navegar al directorio:**
   ```bash
   cd graphQL/api_graph
   ```

2. **Instalar dependencias:**
   ```bash
   npm install
   ```

3. **Configurar variables de entorno:**
   
   Cree un archivo `.env` en el directorio `graphQL/api_graph/`:
   ```env
   PORT=4000
   MONGODB_URI=mongodb://localhost:27017/xray_images
   ```

4. **Iniciar el servicio:**
   
   Modo desarrollo:
   ```bash
   npm run dev
   ```
   
   Modo produccion:
   ```bash
   npm start
   ```

#### 4.3. Servicio MFA (mfa_api)

1. **Navegar al directorio:**
   ```bash
   cd mfa/mfa_api
   ```

2. **Instalar dependencias:**
   ```bash
   npm install
   ```

3. **Configurar variables de entorno:**
   
   Cree un archivo `.env` en el directorio `mfa/mfa_api/`:
   ```env
   PORT=3001
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=xray_mfa
   DB_USER=postgres
   DB_PASSWORD=tu_contrasena
   JWT_SECRET=tu_clave_secreta_jwt
   ```

4. **Inicializar la base de datos:**
   ```bash
   npm run init-db
   ```

5. **Iniciar el servicio:**
   
   Modo desarrollo:
   ```bash
   npm run dev
   ```
   
   Modo produccion:
   ```bash
   npm start
   ```

#### 4.4. Servicio de Recuperacion WhatsApp (wha_recovery)

1. **Navegar al directorio:**
   ```bash
   cd recovery/wha_recovery
   ```

2. **Instalar dependencias:**
   ```bash
   npm install
   ```

3. **Configurar variables de entorno:**
   
   Cree un archivo `.env` en el directorio `recovery/wha_recovery/`:
   ```env
   PORT=3002
   TWILIO_ACCOUNT_SID=tu_account_sid
   TWILIO_AUTH_TOKEN=tu_auth_token
   TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
   API_MED_URL=http://localhost:3000
   ```

4. **Iniciar el servicio:**
   
   Modo desarrollo:
   ```bash
   npm run dev
   ```
   
   Modo produccion:
   ```bash
   npm start
   ```

#### 4.5. API de Machine Learning (API)

##### Opcion A: Instalacion Local (con GPU NVIDIA)

1. **Verificar requisitos de GPU:**
   ```bash
   nvidia-smi
   ```

2. **Instalar NVIDIA Container Toolkit (para Docker):**
   
   En Ubuntu:
   ```bash
   distribution=$(. /etc/os-release;echo $ID$VERSION_ID)
   curl -s -L https://nvidia.github.io/nvidia-docker/gpgkey | sudo apt-key add -
   curl -s -L https://nvidia.github.io/nvidia-docker/$distribution/nvidia-docker.list | sudo tee /etc/apt/sources.list.d/nvidia-docker.list
   sudo apt-get update
   sudo apt-get install -y nvidia-container-toolkit
   sudo systemctl restart docker
   ```

3. **Navegar al directorio:**
   ```bash
   cd api/API
   ```

4. **Construir y ejecutar con Docker Compose:**
   ```bash
   docker-compose up -d
   ```

5. **Verificar el estado:**
   ```bash
   docker-compose logs -f
   ```

##### Opcion B: Instalacion Local (sin GPU - solo CPU)

1. **Navegar al directorio:**
   ```bash
   cd api/API
   ```

2. **Instalar dependencias:**
   ```bash
   pip3 install -r requirements.txt
   ```

3. **Iniciar el servicio:**
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000
   ```

##### Opcion C: Usar Google Colab + Cloudflare Tunnel

1. **Configurar Google Colab:**
   - Abra Google Colab y cargue el codigo del servicio ML
   - Instale las dependencias en el notebook
   - Ejecute el servidor FastAPI

2. **Configurar Cloudflare Tunnel:**
   - Instale cloudflared en Colab
   - Cree un tunel hacia el puerto 8000
   - Anote la URL publica generada

3. **Actualizar configuracion en Flutter:**
   - Configure la URL del tunel en la aplicacion movil

#### 4.6. Aplicacion Flutter (sis_xray)

1. **Navegar al directorio:**
   ```bash
   cd flutter/sis_xray
   ```

2. **Instalar dependencias:**
   ```bash
   flutter pub get
   ```

3. **Configurar endpoints de API:**
   
   Edite el archivo de configuracion (por ejemplo, `lib/config/api_config.dart`) con las URLs de sus microservicios:
   ```dart
   class ApiConfig {
     static const String restApiUrl = 'http://localhost:3000';
     static const String graphqlApiUrl = 'http://localhost:4000/graphql';
     static const String mfaApiUrl = 'http://localhost:3001';
     static const String recoveryApiUrl = 'http://localhost:3002';
     static const String mlApiUrl = 'http://localhost:8000';
   }
   ```

4. **Ejecutar en modo desarrollo:**
   
   Para Android:
   ```bash
   flutter run
   ```
   
   Para iOS (solo en macOS):
   ```bash
   flutter run
   ```
   
   Para Web:
   ```bash
   flutter run -d chrome
   ```

5. **Compilar para produccion:**
   
   Para Android (APK):
   ```bash
   flutter build apk --release
   ```
   
   Para Android (App Bundle):
   ```bash
   flutter build appbundle --release
   ```
   
   Para iOS (solo en macOS):
   ```bash
   flutter build ios --release
   ```

---

### 5. Instalacion en Dispositivos Moviles

#### Para Android

1. **Habilitar instalacion desde fuentes desconocidas:**
   - Vaya a Configuracion > Seguridad
   - Active "Fuentes desconocidas" o "Instalar aplicaciones desconocidas"

2. **Transferir el APK:**
   - El archivo APK se encuentra en: `flutter/sis_xray/build/app/outputs/flutter-apk/app-release.apk`
   - Transfiera el archivo a su dispositivo Android

3. **Instalar el APK:**
   - Abra el archivo APK en su dispositivo
   - Toque "Instalar" y siga las instrucciones

#### Para iOS

1. **Requisitos:**
   - Cuenta de desarrollador de Apple
   - Dispositivo iOS registrado
   - Certificados y perfiles de aprovisionamiento configurados

2. **Desplegar desde Xcode:**
   - Abra el proyecto en Xcode: `flutter/sis_xray/ios/Runner.xcworkspace`
   - Conecte su dispositivo iOS
   - Seleccione su dispositivo como destino
   - Presione el boton "Run" o Cmd+R

---

## Configuracion Adicional

### Configuracion de Servicios Externos

#### Twilio (para recuperacion de contrasena)

1. **Crear cuenta en Twilio:**
   - Registrese en [twilio.com](https://www.twilio.com/)
   - Obtenga su Account SID y Auth Token

2. **Configurar WhatsApp Sandbox:**
   - En el panel de Twilio, vaya a Messaging > Try it out > Send a WhatsApp message
   - Siga las instrucciones para activar el sandbox
   - Anote el numero de WhatsApp proporcionado

3. **Actualizar variables de entorno:**
   - Configure las credenciales en `recovery/wha_recovery/.env`

#### Grafana (opcional - para monitoreo del servicio ML)

1. **Crear cuenta en Grafana Cloud:**
   - Registrese en [grafana.com](https://grafana.com/)
   - Obtenga su URL de Prometheus y API Key

2. **Actualizar configuracion:**
   - Edite `api/API/docker-compose.yml` con sus credenciales de Grafana
   - O configure `GRAFANA_ENABLED=false` si no desea usar monitoreo

### Configuracion de Red / Puertos

Asegurese de que los siguientes puertos esten disponibles:

- 3000: API REST (api_med)
- 3001: Servicio MFA (mfa_api)
- 3002: Servicio de recuperacion WhatsApp (wha_recovery)
- 4000: API GraphQL (api_graph)
- 8000: API de Machine Learning (API)
- 5432: PostgreSQL
- 27017: MongoDB

Si utiliza un firewall, configure las reglas para permitir el trafico en estos puertos.

---

## Verificacion de la Instalacion

### Verificar Microservicios

1. **API REST:**
   ```bash
   curl http://localhost:3000/health
   ```

2. **API GraphQL:**
   ```bash
   curl http://localhost:4000/graphql
   ```

3. **Servicio MFA:**
   ```bash
   curl http://localhost:3001/health
   ```

4. **Servicio de recuperacion:**
   ```bash
   curl http://localhost:3002/health
   ```

5. **API de ML:**
   ```bash
   curl http://localhost:8000/health
   ```

### Verificar Bases de Datos

1. **PostgreSQL:**
   ```bash
   psql -U postgres -d xray_medical -c "SELECT version();"
   ```

2. **MongoDB:**
   ```bash
   mongosh --eval "db.version()"
   ```

---

## Solucion de Problemas Comunes

### Problema: Los microservicios no se inician

**Solucion:**
- Verifique que las dependencias esten correctamente instaladas
- Asegurese de que los archivos `.env` esten configurados correctamente
- Revise los logs de cada servicio para identificar errores especificos
- Verifique que los puertos no esten siendo utilizados por otros procesos

### Problema: Error de conexion a la base de datos

**Solucion:**
- Verifique que PostgreSQL y MongoDB esten ejecutandose:
  ```bash
  # PostgreSQL
  sudo systemctl status postgresql
  
  # MongoDB
  sudo systemctl status mongod
  ```
- Verifique las credenciales en los archivos `.env`
- Asegurese de que las bases de datos hayan sido creadas
- Verifique la configuracion del firewall

### Problema: El servicio de ML no utiliza la GPU

**Solucion:**
- Verifique que NVIDIA Container Toolkit este instalado
- Ejecute `nvidia-smi` para verificar que la GPU sea detectada
- Revise los logs de Docker para ver si hay errores relacionados con CUDA
- Asegurese de que el docker-compose.yml tenga la configuracion de GPU correcta

### Problema: Flutter no compila la aplicacion

**Solucion:**
- Ejecute `flutter doctor` para identificar problemas
- Limpie el cache de Flutter:
  ```bash
  flutter clean
  flutter pub get
  ```
- Verifique que todas las dependencias en `pubspec.yaml` sean compatibles
- Asegurese de tener la version correcta del SDK de Flutter (3.9.2+)

### Problema: Error de red en la aplicacion movil

**Solucion:**
- Verifique que todos los microservicios esten ejecutandose
- Si esta probando en un dispositivo fisico, asegurese de que este en la misma red que el servidor
- Actualice las URLs de API en la configuracion de Flutter
- Verifique que el firewall no este bloqueando las conexiones

### Problema: Error al recuperar contrasena via WhatsApp

**Solucion:**
- Verifique las credenciales de Twilio en el archivo `.env`
- Asegurese de que el numero de WhatsApp este correctamente configurado
- Verifique que el sandbox de Twilio este activo
- Revise los logs del servicio `wha_recovery` para errores especificos

---

## Despliegue en Produccion

### Consideraciones de Seguridad

1. **Variables de entorno:**
   - Nunca incluya archivos `.env` en el control de versiones
   - Use secretos seguros para JWT_SECRET y contrasenas
   - Utilice servicios de gestion de secretos en produccion

2. **Base de datos:**
   - Configure usuarios con permisos minimos necesarios
   - Habilite SSL/TLS para conexiones a la base de datos
   - Implemente respaldos automaticos

3. **API:**
   - Implemente rate limiting
   - Use HTTPS en todos los endpoints
   - Configure CORS adecuadamente
   - Implemente autenticacion y autorizacion robustas

### Opciones de Despliegue

1. **Servicios en la nube:**
   - Render, Heroku, Railway (para microservicios Node.js)
   - MongoDB Atlas (para MongoDB)
   - Neon, Supabase (para PostgreSQL)
   - Google Cloud Run, AWS Lambda (para APIs)

2. **Contenedores:**
   - Docker Swarm
   - Kubernetes
   - AWS ECS/EKS

3. **Aplicacion movil:**
   - Google Play Store (Android)
   - Apple App Store (iOS)

---

## Soporte y Contacto

Para dudas y consultas, escriba al siguiente correo:

**th3alb0@protonmail.com**

---

## Licencia y Creditos

Proyecto de grado | 8vo semestre - Universidad Privada del Valle / La Paz, Bolivia

Desarrollado por: c4l3b534

---

**Nota final:** Este sistema es escalable y puede mejorarse con diferentes arquitecturas. Las sugerencias y contribuciones son bienvenidas.

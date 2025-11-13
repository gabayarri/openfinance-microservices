# Dockerfile para SAGA Producer
FROM eclipse-temurin:17-jdk-alpine

# Definir diretório de trabalho
WORKDIR /app

# Instalar Maven
RUN apk add --no-cache maven

# Copiar arquivos do projeto
COPY pom.xml .
COPY src ./src
COPY mvnw .
COPY mvnw.cmd .
COPY .mvn ./.mvn

# Dar permissão de execução ao mvnw
RUN chmod +x mvnw

# Build da aplicação
RUN ./mvnw clean package -DskipTests

# Expor porta
EXPOSE 5001

# Comando para executar a aplicação
CMD ["java", "-jar", "target/saga-producer-1.0.0.jar"]

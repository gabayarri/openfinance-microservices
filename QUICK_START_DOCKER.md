# 🚀 Quick Start - Docker Hub Deployment

## Comandos Rápidos

### 1. Preparar e Publicar (Uma vez)
```bash
# Fazer login no Docker Hub
docker login

# Construir e publicar todas as imagens (substitua 'seuusuario')
./build_and_push_images.sh seuusuario

# Configurar variáveis de ambiente
cp .env.dockerhub .env
# Edite o .env e coloque seu username do Docker Hub
```

### 2. Executar os Microsserviços
```bash
# Subir todos os serviços usando imagens do Docker Hub
docker-compose -f docker-compose.hub.yml --env-file .env up -d

# Verificar status
docker-compose -f docker-compose.hub.yml ps

# Ver logs
docker-compose -f docker-compose.hub.yml logs -f
```

### 3. Testar os Serviços
```bash
# Exchange Service
curl http://localhost:8001/status

# SAGA Producer  
curl http://localhost:5001/health

# Swagger UI
open http://localhost:8001/docs
```

### 4. Parar os Serviços
```bash
docker-compose -f docker-compose.hub.yml down
```

## 📋 Checklist Rápido

- [ ] Docker instalado e funcionando
- [ ] Conta no Docker Hub criada
- [ ] Login feito: `docker login`
- [ ] Script executado: `./build_and_push_images.sh seuusuario`
- [ ] Arquivo .env configurado com seu username
- [ ] Serviços executando: `docker-compose -f docker-compose.hub.yml up -d`
- [ ] Testes funcionando: `curl http://localhost:8001/status`

## 🎯 URLs dos Serviços

- Exchange Service: http://localhost:8001/docs
- SAGA Producer: http://localhost:5001/health  
- Kafka UI: http://localhost:8080
- NiFi: http://localhost:8090

## 🆘 Problemas Comuns

**Erro de login**: `docker logout && docker login`

**Porta ocupada**: `docker-compose down` ou mude as portas no docker-compose.yml

**Imagem não encontrada**: Verifique se o username no .env está correto

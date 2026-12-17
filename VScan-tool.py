import socket
import argsparse

class color:
        Preto = "\033[1;30m"
        Vermelho = "\033[1;31m"
        Verde = "\033[1;32m"
        Amarelo = "\033[1;33m"
        Azul = "\033[1;34m"
        Magenta = "\033[1;35m"
        Cyan = "\033[1;36m"
        Branco_Cinza_Claro = "\033[1;37m"
        Negrito = "\033[1m"


Portas_inseguras = {
    20: "FTP-DATA - transferência sem criptografia",
    21: "FTP - credenciais podem trafegar sem criptografia",
    23: "TELNET - comunicação sem criptografia",
    69: "TFTP - sem autenticação nativa",
    110: "POP3 - pode transmitir credenciais sem TLS",
    111: "RPCbind - exposição de serviços RPC",
    137: "NetBIOS Name Service - exposição de informações",
    138: "NetBIOS Datagram - protocolo legado",
    139: "NetBIOS Session - compartilhamento legado",
    143: "IMAP - pode transmitir credenciais sem TLS",
    161: "SNMP - comunidades e informações expostas",
    162: "SNMP Trap - informações de monitoramento",
    389: "LDAP - pode operar sem TLS",
    512: "REXEC - execução remota de comandos",
    513: "RLOGIN - acesso remoto legado",
    514: "RSH/Syslog - serviço legado ou sem proteção",
    515: "LPD - serviço de impressão legado",
    520: "RIP - protocolo de roteamento",
    623: "IPMI - interface de gerenciamento",
    2049: "NFS - compartilhamento de arquivos",


    3389: "RDP - acesso remoto",
    5900: "VNC - acesso remoto gráfico",
    5901: "VNC - acesso remoto gráfico",
    5902: "VNC - acesso remoto gráfico",
    10000: "Webmin - painel administrativo",


    1433: "Microsoft SQL Server - banco de dados",
    1521: "Oracle Database - banco de dados",
    3306: "MySQL - banco de dados",
    5432: "PostgreSQL - banco de dados",
    6379: "Redis - armazenamento em memória",
    9200: "Elasticsearch - mecanismo de busca",
    27017: "MongoDB - banco de dados",


    2375: "Docker API - API sem TLS",
    2376: "Docker API - verificar autenticação e TLS",
    3000: "Aplicação web ou painel administrativo",
    4848: "GlassFish Admin - painel administrativo",
    5000: "Aplicação web ou API",
    8080: "HTTP alternativo ou proxy",
    8089: "Splunk - serviço de gerenciamento",
    8443: "HTTPS alternativo ou painel administrativo",
    8888: "HTTP alternativo ou painel administrativo",
    9090: "Prometheus ou painel administrativo",
    9091: "Serviço de monitoramento",
    11211: "Memcached - serviço de cache",
    15672: "RabbitMQ Management - painel administrativo",
    1883: "MQTT - comunicação sem TLS",
    2379: "etcd - armazenamento de configuração",
    2380: "etcd - comunicação entre membros",
    5672: "RabbitMQ AMQP - mensageria",
    9092: "Kafka - mensageria"
}


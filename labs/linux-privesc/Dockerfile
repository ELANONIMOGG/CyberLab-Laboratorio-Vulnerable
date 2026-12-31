FROM ubuntu:22.04

RUN apt-get update && apt-get install -y sudo findutils && rm -rf /var/lib/apt/lists/*

# Usuario sin privilegios
RUN useradd -m -s /bin/bash labuser && echo "labuser:labpass" | chpasswd
# VULNERABLE: sudo sin contraseña para un binario
RUN echo "labuser ALL=(ALL) NOPASSWD: /usr/bin/find" >> /etc/sudoers

# Flag en un directorio protegido
RUN mkdir -p /root/flag && echo "FLAG{linux_privilege_escalation}" > /root/flag/root.txt && chmod 700 /root/flag

USER labuser
WORKDIR /home/labuser

CMD ["/bin/bash"]

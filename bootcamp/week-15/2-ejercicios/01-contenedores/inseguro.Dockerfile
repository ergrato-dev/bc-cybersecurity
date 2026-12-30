# Copia una clave, la usa y la "borra". La clave es inventada.
FROM bc-cybersecurity-lab:1.2.0
WORKDIR /tmp/app
COPY clave.txt .
RUN wc -c clave.txt && rm clave.txt

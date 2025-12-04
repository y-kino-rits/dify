FROM ollama/ollama

COPY ZscalerRootCertificate-2048-SHA256.crt /usr/local/share/ca-certificates/
RUN update-ca-certificates
ENTRYPOINT ["/bin/ollama"]
CMD ["serve"]
Projeto: Criptografia Híbrida (PQC + Clássica)

Simulação Cliente-Servidor com Python + FastAPI

Este projeto implementa um servidor que realiza cifragem híbrida, combinando:
    • Um algoritmo Pós-Quântico (PQC) – Kyber (via OQS Provider ou simulação)
    • Um algoritmo clássico – X25519
    • Uma cifra simétrica – AES-256-GCM

O cliente envia uma mensagem simples usando curl, e o servidor devolve um JSON contendo os elementos criptográficos necessários.

*  O cliente envia o texto puro.
*  O servidor lê policy_pqc.json para saber quais algoritmos usar.
*  O servidor realiza:
    • Geração das chaves (PQC e DH clássico).
    • Encapsulamento KEM (simulado ou real).
    • Derivação da chave simétrica (HKDF-like).
    • Cifragem com AES-GCM.
  Responde com JSON contendo:
    • ciphertext
    • nonce
    • kem_ciphertext
    • chaves públicas


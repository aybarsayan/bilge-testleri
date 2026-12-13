# Yol B: transformers + bitsandbytes 4-bit, OpenAI uyumlu sunucu (CUDA)
# Derleme: docker build -t bilge-tf sunucu
# Çalıştırma: bkz. docker-compose.yml (servis: bilge-tf)
FROM pytorch/pytorch:2.7.1-cuda12.8-cudnn9-runtime

RUN pip install --no-cache-dir "transformers>=4.57" accelerate bitsandbytes sentencepiece protobuf \
    fastapi "uvicorn[standard]" pydantic

WORKDIR /app
COPY sunucu.py /app/sunucu.py
ENV PORT=8082 USE_HUB_KERNELS=NO
EXPOSE 8082
CMD ["sh", "-c", "uvicorn sunucu:app --host 0.0.0.0 --port ${PORT}"]

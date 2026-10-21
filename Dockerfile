FROM python:3.11-slim

WORKDIR /app

# 拷贝核心程序文件与数据
COPY index.html initial_data.json server.py /app/

ENV PORT=8088
ENV AUTO_OPEN=0

EXPOSE 8088

CMD ["python3", "server.py"]

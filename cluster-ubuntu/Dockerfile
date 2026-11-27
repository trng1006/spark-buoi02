FROM apache/spark:3.5.3

USER root

RUN apt-get update && apt-get install -y --no-install-recommends \
    openjdk-11-jdk-headless \
    openssh-server \
    openssh-client \
    curl \
    iputils-ping \
    procps \
    nano \
    sudo \
    python3-pip \
    && rm -rf /var/lib/apt/lists/*

# Cai pyspark, jupyter va pandas cho BT12, BT18 trong moi truong cum
RUN pip3 install --no-cache-dir pyspark==3.5.3 jupyter pandas

# Tao user ubuntu giong moi truong Ubuntu VM trong bai thuc hanh
RUN useradd -m -s /bin/bash ubuntu && \
    echo "ubuntu ALL=(ALL) NOPASSWD:ALL" >> /etc/sudoers && \
    chown -R ubuntu:ubuntu /opt/spark

# Cau hinh SSH server va tao khoa SSH khong mat khau cho user ubuntu
RUN mkdir -p /var/run/sshd /home/ubuntu/.ssh && \
    ssh-keygen -t rsa -P "" -f /home/ubuntu/.ssh/id_rsa && \
    cp /home/ubuntu/.ssh/id_rsa.pub /home/ubuntu/.ssh/authorized_keys && \
    printf "Host *\n    StrictHostKeyChecking no\n    UserKnownHostsFile /dev/null\n    LogLevel ERROR\n" > /home/ubuntu/.ssh/config && \
    chown -R ubuntu:ubuntu /home/ubuntu/.ssh && \
    chmod 700 /home/ubuntu/.ssh && \
    chmod 600 /home/ubuntu/.ssh/id_rsa /home/ubuntu/.ssh/authorized_keys /home/ubuntu/.ssh/config

# Tu dong nhan dien JAVA_HOME va dam bao jps hoat dong tren moi node
RUN JAVA_BIN="$(readlink -f "$(which java)")" && \
    JAVA_HOME_DIR="$(dirname "$(dirname "$JAVA_BIN")")" && \
    JPS_BIN="$(command -v jps || find /usr/lib/jvm -name jps 2>/dev/null | head -n1)" && \
    ln -sf "$JPS_BIN" /usr/local/bin/jps && \
    ln -sf "$JPS_BIN" "$JAVA_HOME_DIR/bin/jps" && \
    printf "\nexport JAVA_HOME=%s\nexport SPARK_HOME=/opt/spark\nexport PATH=\$PATH:\$JAVA_HOME/bin:\$SPARK_HOME/bin:\$SPARK_HOME/sbin\nexport PYSPARK_PYTHON=python3\n" "$JAVA_HOME_DIR" >> /home/ubuntu/.bashrc && \
    mkdir -p /opt/spark/conf && \
    ([ -f /opt/spark/conf/spark-env.sh.template ] && cp /opt/spark/conf/spark-env.sh.template /opt/spark/conf/spark-env.sh || touch /opt/spark/conf/spark-env.sh) && \
    printf "\nexport JAVA_HOME=%s\nexport SPARK_HOME=/opt/spark\nexport SPARK_MASTER_HOST=spark-master\nexport PYSPARK_PYTHON=python3\n" "$JAVA_HOME_DIR" >> /opt/spark/conf/spark-env.sh && \
    chmod +x /opt/spark/conf/spark-env.sh && \
    printf "spark-worker1\nspark-worker2\n" > /opt/spark/conf/workers && \
    chown -R ubuntu:ubuntu /opt/spark/conf

COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

EXPOSE 22 7077 8080 8081 4040 8888

ENTRYPOINT ["/entrypoint.sh"]

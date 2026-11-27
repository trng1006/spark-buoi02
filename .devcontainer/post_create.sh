#!/usr/bin/env bash
set -e

echo "=== Khoi tao moi truong GitHub Codespaces cho Spark Buoi 02 ==="
echo "Ban co the khoi dong cum 3 node Ubuntu Spark Standalone bang lenh:"
echo "  docker compose -f cluster-ubuntu/docker-compose.yml up -d --build"
echo "Sau do truy cap may master:"
echo "  docker exec -it spark-master bash"
echo "Khoi dong cum Spark:"
echo "  start-all.sh"
echo "Mo tab PORTS trong VS Code de xem Spark UI tai cong 8080 va 4040."

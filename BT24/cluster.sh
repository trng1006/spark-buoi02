#!/usr/bin/env bash
# Bài tập 24: Script quản lý cụm Spark Standalone (start, stop, status)
set -u

SPARK_HOME_DIR="${SPARK_HOME:-/opt/spark}"
JAVA_BIN="${JAVA_HOME:-/usr/lib/jvm/java-11-openjdk-amd64}/bin"
MASTER_HOST="${SPARK_MASTER_HOST:-spark-master}"
WORKERS_FILE="$SPARK_HOME_DIR/conf/workers"

usage() {
    echo "Cach dung: $0 {start|stop|status}"
    exit 1
}

check_jps_proc() {
    local host="$1"
    local expected_proc="$2"
    local jps_out=""

    if [ "$host" = "$(hostname)" ] || [ "$host" = "localhost" ] || [ "$host" = "$MASTER_HOST" ]; then
        jps_out="$("$JAVA_BIN/jps" 2>/dev/null || jps 2>/dev/null || true)"
    else
        jps_out="$(ssh -n -o ConnectTimeout=5 -o BatchMode=yes "$host" "$JAVA_BIN/jps" 2>/dev/null || true)"
    fi

    if echo "$jps_out" | grep -qw "$expected_proc"; then
        echo "OK ($expected_proc)"
    else
        echo "LOI (khong thay $expected_proc)"
    fi
}

do_start() {
    echo "Dang khoi dong cum Spark Standalone..."
    "$SPARK_HOME_DIR/sbin/start-all.sh"
}

do_stop() {
    echo "Dang dung cum Spark Standalone..."
    "$SPARK_HOME_DIR/sbin/stop-all.sh"
}

do_status() {
    printf "%-18s | %-12s | %-28s\n" "Node" "Vai tro" "Trang thai tien trinh (jps)"
    printf -- "-------------------+--------------+------------------------------\n"

    master_state="$(check_jps_proc "$MASTER_HOST" "Master")"
    printf "%-18s | %-12s | %-28s\n" "$MASTER_HOST" "Master" "$master_state"

    if [ -f "$WORKERS_FILE" ]; then
        while IFS= read -r w || [ -n "$w" ]; do
            w="$(echo "$w" | sed 's/#.*//' | xargs)"
            [ -z "$w" ] && continue
            w_state="$(check_jps_proc "$w" "Worker")"
            printf "%-18s | %-12s | %-28s\n" "$w" "Worker" "$w_state"
        done < "$WORKERS_FILE"
    else
        echo "Canh bao: Khong tim thay tep $WORKERS_FILE"
    fi

    http_code="$(curl -s -o /dev/null -w "%{http_code}" --connect-timeout 3 "http://$MASTER_HOST:8080" || echo "000")"
    if [ "$http_code" = "200" ]; then
        ui_status="OK (HTTP $http_code)"
    else
        ui_status="LOI (HTTP $http_code)"
    fi
    printf -- "-------------------+--------------+------------------------------\n"
    echo "Spark Master Web UI (http://$MASTER_HOST:8080): $ui_status"
}

case "${1:-}" in
    start)  do_start ;;
    stop)   do_stop ;;
    status) do_status ;;
    *)      usage ;;
esac

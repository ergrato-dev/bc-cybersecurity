#!/usr/bin/env bash
# Recorre la matriz de permisos. La primera columna es lo que debe responder.
# El orden importa: la última petición elimina la cita 83.
code() { curl -s -o /dev/null -w '%{http_code}' -X "$2" -H "Authorization: Bearer token-$1" "http://localhost:5000$3"; }
check() {
  local actual
  actual=$(code "$2" "$3" "$4")
  [ "$1" = "$actual" ] && echo "bien  $1 $2 $3 $4" || echo "FALLA esperaba $1, dio $actual: $2 $3 $4"
}
check 401 nadie GET /citas/81
check 200 ana GET /citas/81
check 404 ana GET /citas/82
check 404 ana GET /citas/999
check 200 jefa GET /citas/82
check 200 ana GET /resultados/c1f0e7
check 404 ana GET /resultados/9ab34d
check 403 ana DELETE /admin/citas/83
check 204 jefa DELETE /admin/citas/83
curl -s -H "Authorization: Bearer token-ana" http://localhost:5000/citas | grep -q 9ab34d \
  && echo "FALLA ana ve códigos de luis en la lista" || echo "bien  la lista de ana solo tiene lo suyo"

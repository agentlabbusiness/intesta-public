#!/bin/sh
set -eu
base=https://intesta.io
curl -fsS "$base/api/v1/entities/intesta.io/facts"
printf '\n'
curl -fsS "$base/api/v1/check-trust/intesta.io?purpose=data_share"
printf '\n'
curl -fsS "$base/api/v1/trust-ladder"
printf '\n'

#!/bin/bash
# r.sh HAND script args
case $1 in i) export WS=/home/claude/ins HAND=insular;; g) export WS=/home/claude/goth HAND=goth;; r) export WS=/home/claude/w HAND=;; esac
shift; cd /home/claude/w/pua/code; exec python3 "$@"

#!/usr/bin/env python3
# Micro-verse Battery – simulador limpo
# 10 % Holy  | 10 % Evo  | 29 % Resonator | 51 % retorno ao universo
import time, json, datetime, os

def ciclo():
    ts = datetime.datetime.utcnow().isoformat()
    raw = 1000                  # unidades de "energia" por ciclo
    holy = raw * 0.10
    evo  = raw * 0.10
    res  = raw * 0.29
    back = raw * 0.51
    log = {"ts":ts,"raw":raw,"holy":holy,"evo":evo,"res":res,"back":back}
    print(json.dumps(log))
    # grava arquivo público (append)
    with open("battery.log","a") as f:
        f.write(json.dumps(log)+"\n")

if __name__ == "__main__":
    print("Battery started – Ctrl+C para parar")
    while True:
        ciclo()
        time.sleep(7)   # 1 ciclo a cada 7 s

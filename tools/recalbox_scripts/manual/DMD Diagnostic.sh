#!/bin/sh
# safe-modify v2 - 2026-12-16 - le DMD est trouve tout seul (adresses annoncees a la Recalbox), plus d'IP fixe.
# 2026-10-31 -- lance le mode DIAGNOSTIC du DMD depuis la Recalbox (meme ecran que la page web /config/diag
# et que le bouton BOOT du DMD) : signal Wi-Fi, qualite, canal, liaison avec CETTE Recalbox (pertes, latence,
# gigue), reconnexions Wi-Fi. Meme mecanisme que les autres scripts manuels : "CMD=..." envoye en UDP brut
# vers le port 5005 du DMD.
# Relancer ce script ARRETE le mode diagnostic (bascule) ; il s'arrete aussi tout seul au bout de 5 minutes.
# Les mesures de latence reposent sur la reponse "PONG" du pont marquee.sh : il doit tourner sur la Recalbox.
DMD_UDP_PORT=5005
# Envoie "$1" a TOUS les DMD annonces a cette Recalbox (/tmp/dmd_udp_ips, tenu par
# dmd_udp_resync.py ; repli : /tmp/dmd_udp_ip) et ecrit leurs adresses, une par ligne.
# Aucune adresse en dur : aucun DMD annonce = rien d'envoye.
send_udp() {
    python3 -c "import socket,sys
ips=[]
for f in sys.argv[3:]:
    try: ips=open(f).read().split()
    except Exception: ips=[]
    if ips: break
s=socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
for ip in ips:
    try:
        s.sendto(sys.argv[1].encode('utf-8','replace'),(ip,int(sys.argv[2])))
        print(ip)
    except Exception: pass" "$1" "$DMD_UDP_PORT" /tmp/dmd_udp_ips /tmp/dmd_udp_ip 2>/dev/null
}
DMD_IPS=$(send_udp "CMD=diag")
if [ -z "$DMD_IPS" ]; then
    echo "Aucun DMD trouve. Verifiez qu'il est allume et sur le meme reseau, et que les scripts sont installes (Mode 9), puis redemarrez la Recalbox."
    exit 1
fi
echo "Mode diagnostic demande au DMD (" $DMD_IPS "). Relancez ce script pour l'arreter (arret automatique apres 5 minutes)."

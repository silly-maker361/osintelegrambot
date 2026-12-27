# -*- coding: utf-8 -*-
from typing import List, Tuple

from utilitis import common

nombre = "maigret"
usage = "/maigret <usuario>"
# --no-autoupdate: не качать базу с GitHub; --no-recursion и -n берегут память/время на 512 МБ
defaultArgs = ["--no-color", "--no-progressbar", "--no-autoupdate", "--no-recursion",
               "--timeout", "10", "-n", "10", "--top-sites", "200",
               "--dns-resolver", "threaded"]

def run(args: List[str]) -> Tuple[str, int]:
    binario = common.resolverBinario("maigret", ayuda="Instala con: pip install maigret")
    usuario = common.validarUsuario(args, usage)
    comando = [binario] + defaultArgs + [usuario]
    return common.ejecutar(comando, nombre)

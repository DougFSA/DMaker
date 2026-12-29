"""A trava que divide a GPU integrada entre os processos pesados do DMaker (a persona realista e o gerador de imagem).

Os dois carregam gigabytes no vídeo integrado, que não divide bem: rodar juntos trava o computador ou estoura a
memória. O nome do arquivo é o histórico (`ditto.lock`, do DMK-74): mantê-lo faz uma versão antiga e a nova também
esperarem uma pela outra.
"""

from __future__ import annotations

from pathlib import Path

from .. import config

GPU_LOCK_NAME = "ditto.lock"


def gpu_lock_path() -> Path:
    """Lido na hora do uso: a pasta de cache muda nos testes."""
    return config.CACHE_DIR / GPU_LOCK_NAME

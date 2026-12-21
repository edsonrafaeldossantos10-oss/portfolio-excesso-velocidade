"""Junta o modelo HTML com a base fictícia e gera o index.html (arquivo único)."""
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
modelo = (raiz / "scripts" / "template.html").read_text(encoding="utf-8")
dados = (raiz / "dados" / "eventos_ficticios.json").read_text(encoding="utf-8").replace("\n", "")
(raiz / "index.html").write_text(modelo.replace("__DADOS__", dados), encoding="utf-8")
print("index.html gerado")

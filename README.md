> **Este jogo mudou:** agora faz parte do [Jogos ao Vivo](https://github.com/viniciuseliel-glitch/jogos) (site e servidor únicos). O site antigo só redireciona para https://viniciuseliel-glitch.github.io/jogos/cinco-letras/

# Cinco Letras ao Vivo

Jogo multiplayer em tempo real, feito para celular: todo mundo tenta descobrir **a mesma palavra de 5 letras**
ao mesmo tempo, com 6 tentativas cada. Você vê ao vivo as cores dos outros (nunca as letras).

- **Página** (`docs/`): GitHub Pages, instalável como app (PWA).
- **Servidor** (`server/`): Node no mini PC, recebe os jogadores via PeerJS (WebRTC) — não precisa abrir porta.
  A palavra secreta e a correção das cores ficam só no servidor.

## Regras
- Verde: letra certa no lugar certo. Amarelo: a letra existe em outro lugar. Escuro: não tem.
- Acentos não importam. O chute precisa ser uma palavra do dicionário (5.397 palavras).
- Depois de 3 erros aparece o tema da palavra como dica.
- Pontos: 120/100/80/60/45/30 conforme a tentativa, +40/+25/+15 para os 3 primeiros a acertar, até +30 pela rapidez.
- A rodada dura até 2min30 (acaba antes quando todos terminam). 5 rodadas por partida: pódio e pontos zerados.
- Quem fica 3 min sem digitar é desconectado; ao voltar para a página reconecta sozinho e as tentativas continuam lá.

## Listas de palavras
`server/palavras5.json` é gerado por `tools/montar-palavras.mjs`: as secretas vêm do banco temático do Palavra Secreta
e os chutes válidos do dicionário `wbrazilian` do Debian (`/usr/share/dict/brazilian`).

## Rodar o servidor
```
cd server
npm install
npm start            # PEER_ID padrão: cinco-letras-srv-t5w2qe
npm test             # confere as cores (letras repetidas) e as listas
```
Teste local: `DEBUG=1 PEER_ID=algum-id-teste RODADAS=2 RODADA_S=90 node server.js` e abra a página com `?srv=algum-id-teste`
(`&perfil=2` simula outro jogador no mesmo navegador).

## Publicar mudanças na página
O Pages guarda cache por 10 min: ao mudar CSS/JS, aumente o `?v=N` no `docs/index.html`. Ícones: `python tools/icones.py`.

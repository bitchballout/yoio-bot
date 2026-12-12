# Contribuindo com o yoio

Obrigado pelo interesse! O yoio é um chatbot brasileiro, open source (MIT),
feito com regras e sem IA. Contribuições são bem-vindas.

## Como contribuir

1. Faça um fork deste repositório.
2. Crie uma branch a partir da `main` com um nome curto do que vai mudar.
3. Faça a alteração mantendo o jeito do projeto: regras, sem IA/LLM e sem
   respostas prontas ensaiadas — o yoio monta as próprias frases.
4. Se mexer no motor, veja também o repositório
   [yoio-motor](https://github.com/bitchballout/yoio-motor).
5. Abra um pull request descrevendo o que mudou e como você testou.

## Reportando problemas e ideias

Abra uma [issue](https://github.com/bitchballout/yoio-bot/issues) com um título
claro, o que você esperava e o que aconteceu. Sugestões também podem ir para
a página de sugestões do site: https://yoio.is-a.software/sugestoes

## Compilação

Requer Android SDK (build-tools e `android.jar`) e JDK.

```bash
bash build-yoio-native.sh
```

## Licença

Ao contribuir, você concorda que sua contribuição será licenciada sob a
[licença MIT](LICENSE).

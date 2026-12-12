# yoio

Bot semi-inteligente, eu acho... Um bot de regras, sem IA/LLM.

- Modelo: **Yoio 3.0 Hummingbird (Beija-Flor)**
- Versão: **10.0**
- Motor: **YIO-2** (segunda geração, aberta na 10.0; repositório `yoio-motor`)
- App Android nativo em Java, sem WebView no app principal
- Login por username, com link mágico opcional (Clerk)
- Pesquisa por dentro: web, Wikipédia, IBGE, PyPI, MDN, npm, GitHub e mais

## Build

Requer Android SDK (build-tools + android.jar) e JDK.

```bash
bash build-yoio-native.sh
```

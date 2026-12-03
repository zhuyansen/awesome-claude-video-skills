# KESTREL AI CITY — 0.2
Original procedural open-world prototype with a single-player remote-rendering mode. No paid AI or generation API is used. The city is stylized, not photorealistic.

## Cloud deployment (on an existing Linux VM with Docker and Compose)
```sh
git clone --single-branch --branch kestrel/ai-city https://github.com/dddjd682-boop/awesome-claude-video-skills.git kestrel-city
cd kestrel-city/ai-city
export CITY_TOKEN="$(openssl rand -hex 32)"
docker compose up --build -d
docker compose logs city
```
Keep CITY_TOKEN private. The container is limited to 2 CPUs and 4 GiB memory, listens on host loopback only, and allows one authenticated streaming session. No automatic infrastructure purchases or scaling. Host billing and availability are external; use an already provisioned free VM. Configure an HTTPS reverse proxy on the VM with WebSocket upgrades to 127.0.0.1:8080; do not expose the plaintext service directly. For private testing, tunnel port 8080 through authorized SSH instead. Use the private token in the client's connection form.

The game is rendered by headless Chromium on the server using software rendering (SwiftShader); JPEG frames are sent via WebSocket at a configured ceiling of 8 FPS by default. The client only decodes images and sends controls. Actual latency and FPS need benchmarking on the chosen VM. This first streaming version does not implement audio, WebRTC, multiplayer, photorealistic models, full physics or durable cloud saves. Browser contexts are discarded when clients disconnect. The idle timeout is two minutes without controls.

## Controls
WASD or arrows: movement; Shift: sprint; E: enter/exit a nearby parked car; N: day/night; R: rain. Follow gold map markers. Parked cars are located near the initial spawn and along one road.

## Stop
```sh
docker compose down
```

## Validation
```sh
npm install --omit=dev
npm run check
```
For runtime validation use a disposable VM or local container with the same CPU architecture: verify correct-token connection produces JPEG frames, incorrect token is rejected, second simultaneous client is rejected, movement changes the view, release clears controls, and disconnect frees the renderer. Verify resource and bandwidth limits before prolonged operation.

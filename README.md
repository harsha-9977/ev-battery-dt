# ev-battery-dt
EV Battery Digital Twin (MVP)

## Quickstart (MVP)

# start services
cd ~/ev-battery-dt/docker
docker compose up -d

# check status
docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"

# start compose
cd model_api
`uvicorn app:app --host 0.0.0.0 --port 8000`

# start publisher
cd ~/ev-battery-dt
source venv/bin/activate
python publisher/publish_sim.py

# run consumer
python mqtt_to_ml.py

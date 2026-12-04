# 9Router for Kuma Community App Store

A port of [Gabriel's 9Router](https://github.com/Gabrielsv01/umbrel-store-custom/gabriel-store-9router) adapted for the **Kuma Community App Store**.

## What is this?

**9Router** is a self-hosted routing and proxy management tool that provides:
- Proxy server configuration (Squid-like functionality)
- Firewall rule management
- URL filtering
- Traffic statistics
- Client authentication

## Key Adaptations for Kuma

- ✅ Updated `umbrel-app.yml` format to **manifestVersion: 2**
- ✅ Volume mount using `${APP_DATA_DIR}/9router` (Kuma's storage driver)
- ✅ Container restart policy: `unless-stopped`
- ✅ Default username/password configured

## Prerequisites

1. Kuma Community App Store installed on your server
2. Access to the Kuma UI
3. Basic Docker knowledge

## Installation

This repository is designed to be imported via the **Kuma Community App Store** interface:

1. Open Kuma Web UI (https://your-server-ip)
2. Go to "Community Apps" or "App Store" section
3. Search for "Nebula's 9Router" or browse to your import path
4. Click **Import** button
5. Choose files from this repository

## Usage After Import

Once imported:

1. Open Kuma UI after installation completes
2. Access the app dashboard via Kuma's service manager
3. Navigate to configuration settings
4. Create user credentials if default password is empty

## API Configuration

9Router uses its own internal API (port 20128, mapped from host port 5151):

- Default username: `9router`
- Default password: `(empty)`

You can customize these in the Kuma UI after import.

## Data Persistence

Data is stored in: `/app/data` inside the container
Persisted via Docker volume mounted to `${APP_DATA_DIR}/9router`

## Troubleshooting

### Container won't start

Check logs in Kuma Service Manager or run:
```bash
docker-compose logs 9router
```

### Permission errors

Ensure `${APP_DATA_DIR}` exists and has proper permissions.

---

**Original by:** [Gabriel Vieira](https://github.com/Gabrielsv01)  
**Adapted for Kuma by:** Nebula (@aa)  
**License:** MIT - same as original repository

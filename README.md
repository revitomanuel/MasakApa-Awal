# web_masakapa

Temukan resep dari bahan yang ada di kulkasmu.

## Cara Run Lokal

### Prerequisites
- Docker Desktop (wajib)
- Node.js v20+ (untuk frontend)

### Langkah

1. Clone repo
```bash
git clone https://github.com/bungatest/web_masakapa.git
cd web_masakapa
```

2. Copy env
```bash
cp .env.example .env
```

3. Jalankan backend + database
```bash
docker compose up --build
```

4. Jalankan frontend (terminal baru)
```bash
cd frontend
npm install
npm run dev
```

5. Akses:
- Backend API : http://localhost:8000
- API Docs    : http://localhost:8000/docs
- Frontend    : http://localhost:5173

## Struktur Tim
| Nama    | Area                      |
|---------|---------------------------|
| Bunga   | DevOps, Image Pipeline    |
| Anggita | ML, Search Engine         |
| Ria     | Backend API, Cache        |
| Vika    | Database, Recipe Endpoint |
| Vito    | Frontend React            |

## Branch Convention
| Branch        | Kegunaan                        |
|---------------|---------------------------------|
| main          | Production, tidak push langsung |
| develop       | Staging, base semua PR          |
| feat/nama     | Fitur baru                      |
| fix/nama      | Bug fix                         |

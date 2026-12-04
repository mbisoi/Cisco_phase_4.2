# React + FastAPI Full-Stack App

## Requirements

- Python 3
- Node.js and npm

## Backend setup

From the repository root, create and activate a virtual environment, then install the Python packages:

```bash
cd BackEnd
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Generate a JWT secret key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Create `BackEnd/.env` and add the generated key along with the other settings:

```env
SECRET_KEY=paste-your-newly-generated-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=sqlite:///./employee.db
```

Create an admin account from the `BackEnd` directory:

```bash
python create_admin.py
```

Enter a password of at least 8 characters when prompted.

### Verify users in SQLite

Install the SQLite command-line tool if needed (Ubuntu/Debian):

```bash
sudo apt install sqlite3
```

From the `BackEnd` directory, open the database:

```bash
sqlite3 employee.db
```

At the `sqlite>` prompt, list the users:

```sql
SELECT id, username, email, role FROM users;
```

Type `.quit` to exit.

Start the backend from the `BackEnd` directory, with the virtual environment activated:

```bash
uvicorn main:app --reload
```

## Frontend setup

Open a second terminal at the repository root and install the frontend packages:

```bash
cd FrontEnd/frontend
npm install
```

Start the frontend:

```bash
npm run dev
```

Open the local URL printed by Vite in your browser.

# React + Vite

This template provides a minimal setup to get React working in Vite with HMR and some ESLint rules.

Currently, two official plugins are available:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Oxc](https://oxc.rs)
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/)

## React Compiler

The React Compiler is not enabled on this template because of its impact on dev & build performances. To add it, see [this documentation](https://react.dev/learn/react-compiler/installation).

## Expanding the ESLint configuration

If you are developing a production application, we recommend using TypeScript with type-aware lint rules enabled. Check out the [TS template](https://github.com/vitejs/vite/tree/main/packages/create-vite/template-react-ts) for information on how to integrate TypeScript and [`typescript-eslint`](https://typescript-eslint.io) in your project.

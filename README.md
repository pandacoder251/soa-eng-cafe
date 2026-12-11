# React Setup Guide

## 1. Prerequisites

Install the following before creating a React project:

- **Node.js** – JavaScript runtime.
- **npm** – Node Package Manager (comes with Node.js).
- **VS Code** – Code editor.

Check installation:

```bash
node -v
npm -v
```

## 2. Create a React Project

Using Vite (recommended):

```bash
npm create vite@latest my-react-app
```

Select:
- Framework: React
- Variant: JavaScript

Navigate to the project:

```bash
cd my-react-app
```

## 3. Install Dependencies

```bash
npm install
```

This installs all dependencies listed in `package.json`.

### Important npm Dependencies

| Package | Purpose |
|---|---|
| react | Core React library |
| react-dom | Renders React components into the DOM |
| vite | Development server and build tool |
| @vitejs/plugin-react | React support for Vite |

Install additional packages when required:

```bash
npm install axios
npm install react-router-dom
npm install lucide-react
```

## 4. React and React DOM

**React:** Used to create reusable UI components.

**React DOM:** Connects React components to the browser DOM.

Example (`src/main.jsx`):

```jsx
import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App.jsx';

ReactDOM.createRoot(
  document.getElementById('root')
).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
```

## 5. Create a Component

`src/App.jsx`

```jsx
function App() {
  return (
    <div>
      <h1>Hello React!</h1>
      <p>My first React application.</p>
    </div>
  );
}

export default App;
```

## 6. Start the Development Server

```bash
npm run dev
```

Open the local URL displayed in the terminal, usually:

```text
http://localhost:5173/
```

## 7. Important npm Commands

| Command | Description |
|---|---|
| `npm install` | Install dependencies |
| `npm install package-name` | Install a package |
| `npm uninstall package-name` | Remove a package |
| `npm run dev` | Start development server |
| `npm run build` | Create production build |
| `npm run preview` | Preview production build |
| `npm update` | Update dependencies |

## 8. React Project Structure

```text
my-react-app/
│
├── node_modules/       # Installed dependencies
├── public/             # Static assets
├── src/
│   ├── assets/         # Images and other assets
│   ├── App.jsx         # Main component
│   ├── main.jsx        # Entry point
│   └── index.css       # Global CSS
│
├── index.html
├── package.json        # Project metadata and dependencies
├── package-lock.json   # Exact dependency versions
└── vite.config.js      # Vite configuration
```

## 9. Important Concepts

- **JSX:** JavaScript XML, used to write HTML-like syntax in JavaScript.
- **Components:** Reusable building blocks of a React application.
- **Props:** Used to pass data between components.
- **State:** Stores dynamic component data.
- **Hooks:** Functions such as `useState` and `useEffect` that enable React features.
- **Virtual DOM:** A lightweight representation of the UI used by React to efficiently update the actual DOM.

## 10. Run the Project

```bash
cd my-react-app
npm install
npm run dev
```
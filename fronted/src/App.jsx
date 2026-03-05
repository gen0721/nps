import { useState } from "react";
import Navbar from "./components/Navbar.jsx";
import Home from "./pages/Home.jsx";
import Profile from "./pages/Profile.jsx";
import Admin from "./pages/Admin.jsx";

export default function App() {
  const [page, setPage] = useState("home");

  const userId = 1;   // пример пользователя
  const adminId = 1;  // пример админа

  return (
    <div className="p-6">
      <Navbar setPage={setPage} />
      {page === "home" && <Home />}
      {page === "profile" && <Profile userId={userId} />}
      {page === "admin" && <Admin adminId={adminId} />}
    </div>
  );
}

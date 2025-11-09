import { Link } from "react-router-dom";

export default function Navbar() {
  return (
    <nav style={{ background: "#ff5e00ff", padding: "10px" }}>
      <Link to="/" style={{ color: "white", marginRight: "20px" }}>Home</Link>
      <Link to="/subjects" style={{ color: "white", marginRight: "20px" }}>Matérias</Link>
      <Link to="/tasks" style={{ color: "white" }}>Tarefas</Link>
    </nav>
  );
}

import { TrueForgeUI } from "@truefoundry/trueforge-ui";

function App() {
  return (
    <div style={{ height: "100dvh" }}>
      <TrueForgeUI
        server={{
          type: "trueforge",
          baseUrl: "http://localhost:8790",
        }}
        layout="sidebar"
        agentConfig={{
          mode: "SingleAgent",
          name: "trueforge-incident-responder",
        }}
      />
    </div>
  );
}

export default App;

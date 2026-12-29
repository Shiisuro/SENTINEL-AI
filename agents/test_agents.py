from agents.log_agent import LogAgent
from agents.network_agent import NetworkAgent

log_agent = LogAgent()
network_agent = NetworkAgent()

print("===== TEST LOG AGENT =====")
log_results = log_agent.run()

print("\n===== TEST NETWORK AGENT =====")
network_results = network_agent.run()

print("\n===== RÉSULTATS GLOBAUX =====")
print("Logs :", log_results)
print("Réseau :", network_results)

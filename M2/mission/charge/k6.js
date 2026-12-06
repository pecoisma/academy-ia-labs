// academy IA by café crème · M2 · kit de mission
// Test de charge par paliers : 10, 20, 40 puis 80 utilisateurs virtuels, 2 minutes chacun.
// Lancement : k6 run -e URL=http://<ton-service>/v1/completions charge/k6.js
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '15s', target: 10 }, { duration: '2m', target: 10 },
    { duration: '15s', target: 20 }, { duration: '2m', target: 20 },
    { duration: '15s', target: 40 }, { duration: '2m', target: 40 },
    { duration: '15s', target: 80 }, { duration: '2m', target: 80 },
    { duration: '30s', target: 0 },
  ],
  thresholds: {
    http_req_duration: ['p(95)<800'],   // TODO : ton objectif de latence, écrit avant de mesurer
    http_req_failed: ['rate<0.01'],
  },
};

const URL = __ENV.URL || 'http://localhost:8000/v1/completions';
const CORPS = JSON.stringify({ prompt: 'Explique en deux phrases ce qu’est un GPU.', max_tokens: 128 }); // TODO : le format de ton serveur

export default function () {
  const r = http.post(URL, CORPS, { headers: { 'Content-Type': 'application/json' }, timeout: '60s' });
  check(r, { 'statut 200': (x) => x.status === 200 });
  sleep(1);
}

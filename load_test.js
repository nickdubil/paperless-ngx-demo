import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '15s', target: 10 },
    { duration: '25s', target: 25 },
    { duration: '10s', target: 0 },
  ],
};

export default function () {
  const params = {
    headers: { Authorization: 'Token 61181d8ead594dd4f7ec89abc04790b966571e94' },
  };
  const res = http.get('http://localhost:8000/api/documents/?query=CloudTech', params);
  check(res, { 'status is 200': (r) => r.status === 200 });
  sleep(0.3);
}

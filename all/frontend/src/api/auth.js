import { BASE_URL } from './config';

export const getUser = async () => {
  const response = await fetch(`${BASE_URL}/api/users/me`, {
    method: 'GET',
    headers: {
      'Content-Type': 'application/json',
    },
  });

  if (!response.ok) {
    throw new Error('网络响应不正常');
  }

  return await response.json();
};
import useSWR from 'swr';
import axiosClient from '../api/axiosClient';

export const useApi = (url: string) => {
  const { data, error, isLoading } = useSWR(url, (url) => axiosClient.get(url).then(res => res.data));
  return { data, error, isLoading };
};

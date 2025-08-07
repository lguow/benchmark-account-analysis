// formatDate

export function formatDate(date) {
  const options = { year: 'numeric', month: 'long', day: 'numeric' };
  return new Date(date).toLocaleDateString('zh-CN', options);
}

// formatTime
export function formatTime(time) {
  const options = { hour: '2-digit', minute: '2-digit', second: '2-digit' };
  return new Date(time).toLocaleTimeString('zh-CN', options);
}
// formatDateTime
export function formatDateTime(dateTime) {
  const date = formatDate(dateTime);
  const time = formatTime(dateTime);
  return `${date} ${time}`;
}

// 加万字
export function addWan(num) {
  if (num >= 10000) {
    return `${Math.floor(num / 10000)}万+`;
  }
  return num;
}

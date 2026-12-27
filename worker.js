let nodes = [];
self.onmessage = e => {
  const { type, payload, query } = e.data;
  if (type === 'LOAD') {
    nodes = payload || [];
    const highEntropy = [...nodes].sort((a, b) => b.entropy - a.entropy).slice(0, 5);
    self.postMessage({ type: 'READY', count: nodes.length, highEntropy });
  } else if (type === 'SEARCH') {
    const q = (query || '').toLowerCase();
    const hits = nodes.filter(n => n.id.toLowerCase().includes(q)).slice(0, 10);
    self.postMessage({ type: 'RESULTS', hits });
  }
};

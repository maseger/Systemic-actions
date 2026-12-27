// Helper for making the place images in ChatGPT through Claude in Chrome.
// Store once per city in chatgpt.com localStorage:
//   localStorage.tslug = '<city>-trail'
//   localStorage.tp    = JSON.stringify({ '<id>-a': '<prompt>', '<id>-f': '<prompt>', ... })
//   localStorage.th    = '(' + <this function's source> + ')'
// Then, per image, in a NEW chat: click the composer, run
//   await eval(localStorage.th)('go', '<id>-a')   -> types the prompt; press Return yourself
// wait about 60 s, click the generated image once, then run
//   await eval(localStorage.th)('dl', '<id>-a')   -> downloads <slug>-<id>-a.png
// Remove the three keys when the city is done.
async function (verb, id) {
  const slug = localStorage.tslug, prompts = JSON.parse(localStorage.tp || '{}');
  if (verb === 'go') {
    const el = document.activeElement;
    if (!el || el === document.body) return 'no composer focused: click it first';
    if (!prompts[id]) return 'no prompt for ' + id;
    document.execCommand('insertText', false, 'Create an image: ' + prompts[id]);
    return 'typed ' + id;
  }
  if (verb === 'dl') {
    const imgs = [...document.querySelectorAll('main img')].filter(i => /generated image/i.test(i.alt || ''));
    if (!imgs.length) return 'no generated image on the page';
    const blob = await (await fetch(imgs[imgs.length - 1].src)).blob();
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = slug + '-' + id + '.png';
    document.body.appendChild(a); a.click(); a.remove();
    return 'ok ' + a.download + ' ' + blob.size;
  }
  return 'unknown verb';
}

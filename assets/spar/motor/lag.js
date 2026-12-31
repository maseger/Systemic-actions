/* Lagspel: ett bord eller en familj delar på en skärm. Laget har ett namn i ställningen; medlemmarnas namn stannar i webbläsaren
   och används bara för att säga vems tur det är att skriva. Platsfrågan och de tre frågorna går runt, och turen flyttas ett steg per del.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
window.SparLag = (function () {
  'use strict';
  var P = window.SPAR, S = P.S, NYCKEL = P.slug + '-lag', med = [];
  try { med = (JSON.parse(localStorage.getItem(NYCKEL) || '[]') || []).filter(function (x) { return typeof x === 'string'; }).slice(0, 12); } catch (e) {}
  function dela(t) { return String(t).split(/[,;\n]| och | and | & /i).map(function (x) { return x.replace(/\s+/g, ' ').trim().slice(0, 24); }).filter(Boolean).slice(0, 12); }
  function tur(d, i) { return med.length > 1 ? med[(d - 1 + i) % med.length] : ''; }   // i: 0 är platsen, 1–3 är a, b och c
  function rad(d, i) { var n = tur(d, i); return n ? n + S(' skriver', ' writes') : ''; }
  function lista() { return med.length > 1 ? med.slice(0, -1).join(', ') + S(' och ', ' and ') + med[med.length - 1] : ''; }
  function form(f, namn) {   // lägger till valet i namnformuläret
    var et = f.querySelector('label'), ensam = et.textContent, k = document.createElement('button'), l = document.createElement('label'), i = document.createElement('input'), box = document.createElement('div'), pa = med.length > 1;
    k.type = 'button'; k.className = 'lank lagval'; box.className = 'lagbox'; l.className = et.className; l.htmlFor = i.id = namn.id + '-lag'; i.maxLength = 200; i.autocomplete = 'off'; i.placeholder = S('Eva, Bo, Kim', 'Eva, Bob, Kim'); l.textContent = S('Vilka är med? Skriv komma emellan.', 'Who is playing? Separate with commas.'); i.value = med.join(', ');
    box.appendChild(l); box.appendChild(i); namn.parentNode.insertBefore(box, namn.nextSibling); f.appendChild(k);
    function rita() { box.hidden = !pa; k.textContent = pa ? S('Jag spelar ensam', 'I am playing alone') : S('Vi är ett lag på den här skärmen', 'We are a team on this screen'); et.textContent = pa ? S('Lagets namn', 'Name of the team') : ensam; }
    k.addEventListener('click', function () { pa = !pa; rita(); (pa && namn.value ? i : namn).focus(); });
    f.addEventListener('submit', function () { med = pa ? dela(i.value) : []; try { localStorage.setItem(NYCKEL, JSON.stringify(med)); } catch (e) {} }, true);
    rita();
  }
  return { form: form, rad: rad, lista: lista };
})();

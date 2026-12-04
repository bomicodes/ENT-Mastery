/* v47.0 shared renderer: turns a topic section's prose into short bulleted lines.
   Usage: structureTopicText(rootElement). Any element with class "tt-source"
   (hidden, holding raw text) is expanded into the sibling ul.tt-list. */
(function(){
  var segmenter = ('Segmenter' in Intl) ? new Intl.Segmenter('en', {granularity: 'sentence'}) : null;
  function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
  function mdInline(s){return esc(s).replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>');}
  // Keep "**Label.**" pairs in one segment (period read as a sentence boundary).
  function normalizeBoldBoundary(s){return s.replace(/\.(\*\*)(\s|$)/g,'$1.$2');}
  function splitLongClause(piece){
    if(piece.length < 170) return [piece];
    // Split only at semicolons outside parentheses, and never leave a stub clause.
    var parts = [], depth = 0, start = 0;
    for(var i = 0; i < piece.length; i++){
      var ch = piece[i];
      if(ch === '(') depth++;
      else if(ch === ')') depth = Math.max(0, depth-1);
      // v101: split only where the next clause starts a new item ("II = ...", "**Label**", "GPA ..."), never
      // before a lowercase continuation such as "; a granulomatous process ...", which would orphan a fragment.
      else if(ch === ';' && depth === 0 && /^\s+(\*\*|[A-Z0-9])/.test(piece.slice(i+1))){
        parts.push(piece.slice(start, i).trim()); start = i + 1;
      }
    }
    parts.push(piece.slice(start).trim());
    parts = parts.filter(Boolean).reduce(function(acc, p){
      if(acc.length && (p.length < 60 || acc[acc.length-1].length < 60)) acc[acc.length-1] += '; ' + p;
      else acc.push(p);
      return acc;
    }, []);
    if(parts.length < 2) return [piece];
    return parts.map(function(p,i){return i < parts.length-1 ? p.replace(/[.;]?$/,';') : p;});
  }
  // v101: inline source tags such as "(Cummings 7e, Ch 139, p 2107)" or "(Haugen et al., Thyroid 2016)" are
  // lifted out of the bullets and listed in a collapsed "Sources" drop-down under the section.
  var BOOK = /^(Cummings|Pasha|Bluestone(?: & Stool)?|K\.?\s?J\.? Lee|Flint|Bailey|Johnson|Operative Techniques in Laryngology|Laryngology|Sinus Atlas|Atlas of Endoscopic Sinus and Skull Base Surgery|H&N Surgery Atlas|H&N Atlas|Head and Neck Surgery Atlas)(\s+\d+e\b|\s+(19|20)\d\d\b|\s*,|\s*Ch\b|\s*$)/;
  var CH_ONLY = /^Ch\s+\d+\b/;
  var CITE_WORDS = {et:1, al:1, p:1, pp:1, ch:1, and:1, e:1, de:1, van:1, von:1, der:1, 'in':1, reaffirmed:1, update:1, consensus:1, guideline:1, criteria:1};
  function isCite(part){
    part = part.trim();
    if(BOOK.test(part) || CH_ONLY.test(part)) return true;
    var t = part.replace(/"[^"]*"|“[^”]*”/g, '');
    var words = t.match(/[A-Za-zÀ-ž][A-Za-zÀ-ž'’\-]*/g) || [];
    for(var i = 0; i < words.length; i++){
      var w = words[i]; if(w[0] !== w[0].toUpperCase() && !CITE_WORDS[w.toLowerCase()]) return false;
    }
    return /\b(19|20)\d\d\b/.test(t) && /^[A-Z]/.test(part);
  }
  var PAREN = /\s*\((?:[^()]|\([^()]*\))*\)/g;
  function extractCites(text){
    var cites = [];
    var out = text.replace(PAREN, function(raw){
      var lead = raw.match(/^\s*/)[0], inner = raw.trim().slice(1, -1);
      var parts = inner.split(/;\s+|\s+\/\s+/), keep = [], found = [];
      parts.forEach(function(p){ (isCite(p) ? found : keep).push(p.trim()); });
      if(!found.length) return raw;
      cites = cites.concat(found);
      return keep.length ? lead + '(' + keep.join('; ') + ')' : '';
    });
    out = out.replace(/[ \t]+([.,;:])/g, '$1').replace(/([.,;:])\1+/g, '$1').replace(/[ \t]{2,}/g, ' ').replace(/(^|\n)[ \t]+/g, '$1');
    return {text: out, cites: cites};
  }
  window.extractTopicCites = extractCites;
  function sentences(text){
    var out = [];
    text.split(/\n\s*\n/).forEach(function(para){
      para = para.trim(); if(!para) return;
      var segs = segmenter ? Array.from(segmenter.segment(para)).map(function(x){return x.segment.trim();}).filter(Boolean) : [para];
      // Re-join fragments that split inside a bold span.
      var merged = [];
      segs.forEach(function(s){
        var prev = merged.length ? merged[merged.length-1] : null;
        if(prev && ((prev.match(/\*\*/g)||[]).length % 2 === 1)) merged[merged.length-1] = prev + ' ' + s;
        // v99: a segment that is only a source tag, e.g. "(Cummings 7e, Ch 67, p 955)", stays with the sentence before it.
        else if(prev && /^(\([^()]*(\([^()]*\)[^()]*)*\)\s*)+\.?$/.test(s)) merged[merged.length-1] = prev + ' ' + s;
        else merged.push(s);
      });
      out = out.concat(merged);
    });
    return out;
  }
  window.structureTopicText = function(root){
    (root || document).querySelectorAll('.tt-source').forEach(function(src){
      if(src.dataset.done) return; src.dataset.done = '1';
      var list = src.nextElementSibling; if(!list || !list.classList.contains('tt-list')) return;
      var ex = extractCites((src.textContent || '').trim());
      var text = normalizeBoldBoundary(ex.text.trim()); if(!text) return;
      // v102: a bold label ("**von Willebrand disease subtypes**:") after a finished sentence always starts a new
      // bullet, even when it begins lowercase, which the sentence splitter would otherwise glue to the line before
      text = text.replace(/([.!?)\]])[ \t]+(?=\*\*[^*\n]{1,90}\*\*\s*:)/g, '$1\n\n');
      // keep initials such as "K.J. Lee" or "et al." from being read as sentence ends
      text = text.replace(/\b([A-Z])\.([A-Z])\.(?=\s)/g, '$1\uE000$2\uE000').replace(/\bet al\.(?=\s+[a-z(,])/g, 'et al\uE000');
      var pieces = [];
      sentences(text).flatMap(splitLongClause).forEach(function(piece){
        var prev = pieces.length ? pieces[pieces.length-1] : null;
        // v101: a lowercase continuation after a quoted question or a semicolon belongs to the line before
        if(prev && /^[a-z]/.test(piece) && /([?!]['"’”]?|;)$/.test(prev)) pieces[pieces.length-1] = prev + ' ' + piece;
        // a sentence that simply starts lowercase gets a capital (but not names such as cVEMP)
        else pieces.push(/^[a-z]+\b/.test(piece) && !/^[a-z]+[A-Z]/.test(piece) ? piece[0].toUpperCase() + piece.slice(1) : piece);
      });
      pieces.forEach(function(piece){
        piece = piece.replace(/\uE000/g, '.');
        if(!/[A-Za-z0-9]/.test(piece)) return;
        var li = document.createElement('li'); li.innerHTML = mdInline(piece); list.appendChild(li);
      });
      // "Ch 173, p 2609" right after "Cummings 7e, Ch 172, ..." is from the same book
      var lastBook = '';
      ex.cites = ex.cites.map(function(c){
        var m = c.match(BOOK); if(m){ lastBook = c.slice(0, c.search(/,?\s*Ch\b|,|$/)).trim(); return c; }
        return (CH_ONLY.test(c) && lastBook) ? lastBook + ', ' + c : c;
      });
      var seen = {}, uniq = ex.cites.filter(function(c){ var k = c.replace(/\s+/g, ' ').toLowerCase(); if(seen[k]) return false; seen[k] = 1; return true; });
      if(uniq.length){
        var det = document.createElement('details'); det.className = 'tt-cites';
        det.innerHTML = '<summary>Sources <span class="tt-cites-n">' + uniq.length + '</span></summary><ul>' +
          uniq.map(function(c){ return '<li>' + esc(c) + '</li>'; }).join('') + '</ul>';
        list.parentNode.insertBefore(det, list.nextSibling);
      }
    });
  };
  document.addEventListener('DOMContentLoaded', function(){ window.structureTopicText(document); });
})();

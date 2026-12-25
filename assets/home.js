/* neartennis.com homepage: live club map from data/club_facts.json (the same feed the app reads).
   Map: MapLibre GL JS (vendored, BSD-3) with OpenFreeMap tiles (free, no key, no request limits). */
(function(){
  "use strict";
  var APPURL = "https://apps.apple.com/app/id6767210713";
  var STYLE = "https://tiles.openfreemap.org/styles/liberty";
  var isPhone = window.matchMedia("(max-width:600px)").matches;
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function(id){ return document.getElementById(id); };

  // Indoor season label, November through March
  var mo = new Date().getMonth();
  if(mo >= 10 || mo <= 2){ $("season").hidden = false; }
  if(isPhone){ $("q").placeholder = "Town, ZIP or club"; }
  // Phones use the "more map" layout: <body class="compact">, styled only inside the max-width:600px media query.

  // ---- Opener: every indoor club lights up as a yellow dot over the dimmed map, the live count counts up,
  // then the map brightens. Once per browser session (sessionStorage, never sent anywhere), tap to skip,
  // hard cap 4.5 s, skipped for reduced motion. CSS also hides it after 6 s if this script fails.
  var intro = $("intro"), introDone = false, introStarted = false, seen = false;
  try{ seen = sessionStorage.getItem("nt.intro") === "1"; }catch(e){}
  var CLUB_OPACITY = [["cl-shadow","circle-opacity"],["cl","circle-opacity"],["cl","circle-stroke-opacity"],["cl-dot","circle-opacity"],
    ["cl-dot","circle-stroke-opacity"],["cl-count","text-opacity"],["out","circle-opacity"],["out","circle-stroke-opacity"],["pin","icon-opacity"]];
  function clubOpacity(v){
    if(!map) return;
    CLUB_OPACITY.forEach(function(x){ if(map.getLayer(x[0])) map.setPaintProperty(x[0], x[1], v); });
  }
  function endIntro(){
    if(introDone) return; introDone = true;
    document.body.classList.add("ready");
    clubOpacity(1);
    if(!intro) return;
    intro.classList.add("out");
    setTimeout(function(){ if(intro && intro.parentNode) intro.parentNode.removeChild(intro); }, 650);
  }
  if(!intro || reduceMotion || seen || /[?&]intro=0\b/.test(location.search)){
    if(intro && intro.parentNode) intro.parentNode.removeChild(intro);
    intro = null; endIntro();
  } else {
    intro.addEventListener("click", endIntro);
    document.addEventListener("keydown", function(e){ if(e.key === "Escape") endIntro(); });
    setTimeout(function(){ if(!introStarted) endIntro(); }, 4500);
  }
  function playIntro(){
    if(introStarted) return;
    if(introDone || !intro || !map) { endIntro(); return; }
    introStarted = true;
    try{ sessionStorage.setItem("nt.intro", "1"); }catch(e){}
    var cv = $("introDots"), dpr = Math.min(window.devicePixelRatio || 1, 2);
    var W = window.innerWidth, H = window.innerHeight;
    cv.width = W*dpr; cv.height = H*dpr;
    var g = cv.getContext("2d"); g.scale(dpr, dpr);
    var box = map.getContainer().getBoundingClientRect(), pts = [];
    records.forEach(function(r){
      if(!isIndoor(r)) return;
      var p = map.project([r.lon, r.lat]), x = box.left + p.x, y = box.top + p.y;
      if(x > -10 && x < W + 10 && y > -10 && y < H + 10) pts.push({x:x, y:y, d:Math.random()*0.8});
    });
    var total = records.filter(isIndoor).length, nEl = $("introN");
    intro.classList.add("dim");
    var t0 = null, FADE_IN = 950, HOLD = 650, POP = 240;
    function frame(ts){
      if(introDone) return;
      if(t0 === null) t0 = ts;
      var t = ts - t0;
      g.clearRect(0, 0, W, H);
      for(var i = 0; i < pts.length; i++){
        var a = Math.max(0, Math.min(1, (t - pts[i].d*FADE_IN) / POP));
        if(a <= 0) continue;
        var pop = 1 + 0.6*Math.max(0, 1 - a);           // each dot lands a little big, then settles
        g.globalAlpha = 0.28*a; g.fillStyle = "#d9ef3a";
        g.beginPath(); g.arc(pts[i].x, pts[i].y, 6.5*pop, 0, Math.PI*2); g.fill();
        g.globalAlpha = a;
        g.beginPath(); g.arc(pts[i].x, pts[i].y, 2.7*pop, 0, Math.PI*2); g.fill();
      }
      g.globalAlpha = 1;
      var k = Math.min(1, t / (FADE_IN + POP)); k = 1 - Math.pow(1 - k, 3);
      nEl.textContent = Math.round(total*k).toLocaleString("en-US");
      if(t < FADE_IN + POP + HOLD) requestAnimationFrame(frame); else endIntro();
    }
    requestAnimationFrame(frame);
  }

  // ---- Access model (colour + glyph, never colour alone) ----
  var ACCESS = {
    yes:          {key:"yes",     color:"#15a34a", acls:"a-yes",     label:"Open to non-members"},
    limited:      {key:"limited", color:"#e08a1e", acls:"a-limited", label:"Some public court time"},
    members_only: {key:"members", color:"#64748b", acls:"a-members", label:"Members only"},
    unknown:      {key:"unknown", color:"#aab6c4", acls:"a-unknown", label:"Access not confirmed yet"}
  };
  function acc(r){ return ACCESS[(r.facts && r.facts.publicPlay) || "unknown"] || ACCESS.unknown; }
  function isIndoor(r){ return !!(r.facts && r.facts.indoor === true); }
  function isOpen(r){ var p = r.facts && r.facts.publicPlay; return isIndoor(r) && (p === "yes" || p === "limited"); }
  // "limited" takes guests or class players only, so it never counts as open to non-members
  function isYes(r){ return isIndoor(r) && r.facts.publicPlay === "yes"; }
  function stateOf(a){ var m = String(a||"").match(/,\s*([A-Z]{2})(?:\s+\d{5}(?:-\d{4})?)?\s*$/); return m ? m[1] : null; }
  function townOf(a){ var p = String(a||"").split(","); return (p.length >= 3 ? p[p.length-2] : p[0] || "").trim(); }
  function placeOf(r){ var t = townOf(r.address), s = stateOf(r.address); return t + (s && t !== s ? ", " + s : ""); }
  // "$40-$60", "6-9am", "Mon-Fri", "Sept-May" read as ranges ("to"). Hyphenated words
  // (non-member, drop-in, 90-minute) keep their hyphen.
  var WHEN = "(?:mon|tue|wed|thu|fri|sat|sun|jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\\.?";
  var RANGE = new RegExp("(\\d\\s?[ap]?m?|\\d\\s?[ap]\\.m\\.|\\b(?:am|pm|noon|midnight|open|day)|\\b" + WHEN + ")\\s*[\u2012-\u2014\\-]\\s*(?=\\$?\\.?\\d|(?:" + WHEN + "|noon|midnight|close|memorial|labor)\\b)", "gi");
  function fmtRate(s){ return String(s).replace(RANGE, "$1 to ").replace(/\s+\|\s+/g, ": "); }
  function esc(s){ return String(s == null ? "" : s).replace(/[&<>"']/g, function(c){ return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]; }); }
  function miles(a, b, c, d){
    var R = 3958.8, t = Math.PI/180, x = (c-a)*t, y = (d-b)*t;
    var h = Math.sin(x/2)*Math.sin(x/2) + Math.cos(a*t)*Math.cos(c*t)*Math.sin(y/2)*Math.sin(y/2);
    return 2*R*Math.asin(Math.sqrt(h));
  }
  function setStatus(t){ $("statustxt").textContent = t; }
  var toastT;
  function toast(msg, ms){
    var el = $("toast"); el.textContent = msg; el.classList.add("on");
    clearTimeout(toastT); toastT = setTimeout(function(){ el.classList.remove("on"); }, ms || 4200);
  }

  // ---- Data ----
  // Left off the state pages too (copy_fixes.json, "hide"): nothing public confirms its indoor courts.
  var HIDE = {"orange-lawn-tennis-club-south-orange":1};
  var STATES = {AL:"Alabama", AK:"Alaska", AZ:"Arizona", AR:"Arkansas", CA:"California", CO:"Colorado", CT:"Connecticut", DE:"Delaware", DC:"Washington DC", FL:"Florida", GA:"Georgia", HI:"Hawaii", ID:"Idaho", IL:"Illinois", IN:"Indiana", IA:"Iowa", KS:"Kansas", KY:"Kentucky", LA:"Louisiana", ME:"Maine", MD:"Maryland", MA:"Massachusetts", MI:"Michigan", MN:"Minnesota", MS:"Mississippi", MO:"Missouri", MT:"Montana", NE:"Nebraska", NV:"Nevada", NH:"New Hampshire", NJ:"New Jersey", NM:"New Mexico", NY:"New York", NC:"North Carolina", ND:"North Dakota", OH:"Ohio", OK:"Oklahoma", OR:"Oregon", PA:"Pennsylvania", RI:"Rhode Island", SC:"South Carolina", SD:"South Dakota", TN:"Tennessee", TX:"Texas", UT:"Utah", VT:"Vermont", VA:"Virginia", WA:"Washington", WV:"West Virginia", WI:"Wisconsin", WY:"Wyoming"};
  function statePage(s){ return "/indoor-tennis/" + STATES[s].toLowerCase().replace(/[^a-z0-9]+/g, "-") + "/"; }
  function phoneOf(p){
    var m = String(p || "").trim().match(/^\D*1?\D*(\d{3})\D*(\d{3})\D*(\d{4})$/);
    return m ? {t:"(" + m[1] + ") " + m[2] + "-" + m[3], u:"tel:+1" + m[1] + m[2] + m[3]} : null;
  }
  function webOf(u){ return /^https?:\/\//i.test(u || "") ? u : null; }
  var records = [], filter = "indoor";
  var dataReady = fetch("data/club_facts.json", {cache:"no-cache"}).then(function(res){
    if(!res.ok) throw new Error("http " + res.status);
    return res.json();
  }).then(function(data){
    records = ((data && data.records) || []).filter(function(r){ return typeof r.lat === "number" && typeof r.lon === "number" && !HIDE[r.id]; });
    var open = records.filter(isYes).length, states = {};
    // the states those clubs are in, not every state on the map
    records.filter(isYes).forEach(function(r){ var s = stateOf(r.address); if(s) states[s] = 1; });
    var hasDC = !!states.DC; delete states.DC;
    var n = Object.keys(states).length;
    if(open > 0 && n > 0){
      $("n-net").textContent = open.toLocaleString("en-US");
      $("n-states").textContent = n;
      $("n-states-label").textContent = (n === 1 ? "state" : "states") + (hasDC ? " + DC" : "");
      $("liveline").hidden = false;
      $("mini-sub").textContent = open.toLocaleString("en-US") + " open to non-members";
    }
    var d = new Date(String(data.generated || "").replace(" ", "T"));
    if(!isNaN(d)){
      $("updated").textContent = d.toLocaleDateString("en-US", {month:"short", day:"numeric", year:"numeric"});
      $("updated-wrap").hidden = false;
    }
    return records;
  });
  dataReady.catch(function(err){
    setStatus("Clubs load in the app");     // numbers stay hidden rather than showing 0
    console.warn("club_facts load failed:", err);
  });

  // ---- Map ----
  var map = null;
  try{
    if(typeof maplibregl === "undefined") throw new Error("map library missing");
    map = new maplibregl.Map({
      container:"map", style:STYLE, center:[-88, 40.5], zoom:isPhone ? 2.4 : 3.6, minZoom:2, maxZoom:17,
      attributionControl:false, dragRotate:false, pitchWithRotate:false, touchPitch:false, cooperativeGestures:false
    });
    map.touchZoomRotate.disableRotation();
    map.keyboard.disableRotation && map.keyboard.disableRotation();
    map.addControl(new maplibregl.NavigationControl({showCompass:false}), "top-right");
    map.addControl(new maplibregl.AttributionControl({compact:true}), "bottom-left");
  }catch(e){
    map = null; console.warn("map unavailable:", e);
    setStatus("The map needs a newer browser. The app has everything.");
  }
  var mapReady = map ? new Promise(function(res){ map.on("load", res); }) : Promise.reject(new Error("no map"));
  mapReady.catch(function(){});
  if(map){ map.on("error", function(e){ console.warn("map error:", e && e.error); }); }

  // Pin images drawn on a canvas (crisp at 2x, no network)
  function pinImage(color, drawGlyph){
    var s = 2, W = 30, H = 32, c = document.createElement("canvas");
    c.width = W*s; c.height = H*s;
    var g = c.getContext("2d"); g.scale(s, s);
    g.beginPath(); g.arc(15, 16.5, 12.6, 0, Math.PI*2); g.fillStyle = "rgba(9,20,38,.22)"; g.fill();
    g.beginPath(); g.arc(15, 15, 12, 0, Math.PI*2); g.fillStyle = color; g.fill();
    g.lineWidth = 2; g.strokeStyle = "#fff"; g.stroke();
    g.save(); g.translate(7, 7); g.strokeStyle = "#fff"; g.fillStyle = "#fff"; g.lineCap = "round"; g.lineJoin = "round";
    drawGlyph(g); g.restore();
    return g.getImageData(0, 0, W*s, H*s);
  }
  var GLYPHS = {
    yes: function(g){ g.lineWidth = 2.2; g.stroke(new Path2D("M3.6 8.4l2.6 2.6 5.8-6.2")); },
    limited: function(g){ g.lineWidth = 1.7; g.beginPath(); g.arc(8, 8, 5.4, 0, Math.PI*2); g.stroke(); g.fill(new Path2D("M8 2.6a5.4 5.4 0 0 1 0 10.8z")); },
    members: function(g){ g.fill(new Path2D("M5.2 7.3h5.6a1.2 1.2 0 0 1 1.2 1.2v3.5a1.2 1.2 0 0 1-1.2 1.2H5.2A1.2 1.2 0 0 1 4 12V8.5a1.2 1.2 0 0 1 1.2-1.2z")); g.lineWidth = 1.6; g.stroke(new Path2D("M5.6 7.3V6a2.4 2.4 0 0 1 4.8 0v1.3")); },
    unknown: function(g){ g.lineWidth = 1.9; g.stroke(new Path2D("M5.7 5.9a2.3 2.3 0 1 1 3.2 2.1c-.6.3-.9.8-.9 1.4v.5")); g.beginPath(); g.arc(8, 12.3, 1.15, 0, Math.PI*2); g.fill(); }
  };

  function features(){
    var out = [];
    for(var i = 0; i < records.length; i++){
      var r = records[i];
      if(filter === "indoor" && !isIndoor(r)) continue;
      if(filter === "net" && !isOpen(r)) continue;
      out.push({type:"Feature", geometry:{type:"Point", coordinates:[r.lon, r.lat]},
                properties:{i:i, indoor:isIndoor(r), icon:"p-" + acc(r).key}});
    }
    return {type:"FeatureCollection", features:out};
  }
  function render(){
    var fc = features(), n = fc.features.length;
    if(map && map.getSource("clubs")) map.getSource("clubs").setData(fc);
    setStatus(filter === "indoor" ? n.toLocaleString("en-US") + " indoor clubs on the map"
            : filter === "net" ? records.filter(isYes).length.toLocaleString("en-US") + " open to non-members, " + (n - records.filter(isYes).length).toLocaleString("en-US") + " more for guests and classes"
            : n.toLocaleString("en-US") + " clubs and courts");
  }

  function popupHtml(r){
    var f = r.facts || {}, a = acc(r);
    var h = '<div class="pop-name">' + esc(r.name) + '</div><div class="pop-town">' + esc(placeOf(r)) + '</div>';
    h += '<div class="pop-meta">' + esc(isIndoor(r) ? "Indoor" + (f.indoorCourts ? " · " + f.indoorCourts + " courts" : "")
          : f.indoor === false ? "Outdoor courts" : "Indoor courts not confirmed yet") + '</div>';
    h += '<div class="pop-access ' + a.acls + '"><span class="ad"></span>' + esc(a.label) + '</div>';
    if(f.nonMemberRate && f.publicPlay !== "members_only"){
      h += /^free\.?$/i.test(f.nonMemberRate.trim()) ? '<div class="pop-rate"><b>Free</b> to play</div>'
         : '<div class="pop-rate' + (f.nonMemberRate.length > 70 ? " long" : "") + '">' + (isIndoor(r) ? "Non-member rate" : "Price") + ' <b>' + esc(fmtRate(f.nonMemberRate)) + '</b></div>';
    }
    var ph = phoneOf(f.phone), web = webOf(f.website), s = stateOf(r.address), links = "";
    if(ph) links += '<a href="' + ph.u + '">' + esc(ph.t) + '</a>';
    if(web) links += '<a href="' + esc(web) + '" rel="noopener">Website</a>';
    if(isIndoor(r) && STATES[s]) links += '<a href="' + statePage(s) + '#' + esc(r.id) + '">Hours and guest rules</a>';
    if(links) h += '<div class="pop-links">' + links + '</div>';
    h += '<a class="pop-get" href="' + APPURL + '" rel="noopener"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>Get directions in the app</a>';
    return h;
  }
  var popup = null;
  function openPopup(r){
    if(!map) return;
    if(popup) popup.remove();
    popup = new maplibregl.Popup({closeButton:true, maxWidth:"250px", offset:15, focusAfterOpen:false})
      .setLngLat([r.lon, r.lat]).setHTML(popupHtml(r)).addTo(map);
  }

  // On a phone the whole country is too small to read, so start on the visitor's region,
  // guessed from the browser's time zone (no location prompt, nothing sent anywhere).
  function regionBand(){
    var tz = ""; try{ tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; }catch(e){}
    if(/^America\/(New_York|Detroit|Indiana|Kentucky|Toronto|Montreal)/.test(tz)) return [-91, -60];
    if(/^America\/(Chicago|Menominee|North_Dakota|Winnipeg|Regina)/.test(tz)) return [-105, -84];
    if(/^America\/(Denver|Boise|Phoenix|Edmonton)/.test(tz)) return [-118, -100];
    if(/^America\/(Los_Angeles|Vancouver)/.test(tz)) return [-126, -112];
    return null;
  }
  function fitAll(){
    var pts = records.filter(isIndoor); if(!pts.length) pts = records;
    var band = isPhone ? regionBand() : null;
    if(band){
      var inBand = pts.filter(function(r){ return r.lon >= band[0] && r.lon <= band[1]; });
      if(inBand.length >= 5) pts = inBand;
    }
    if(!pts.length) return;
    var b = new maplibregl.LngLatBounds();
    pts.forEach(function(r){ b.extend([r.lon, r.lat]); });
    map.fitBounds(b, {padding: isPhone ? {top:120, bottom:34, left:34, right:34} : {top:150, bottom:60, left:60, right:400}, duration:0, maxZoom:9});
  }

  Promise.all([mapReady, dataReady]).then(function(){
    Object.keys(GLYPHS).forEach(function(k){
      var color = {yes:"#15a34a", limited:"#e08a1e", members:"#64748b", unknown:"#aab6c4"}[k];
      map.addImage("p-" + k, pinImage(color, GLYPHS[k]), {pixelRatio:2});
    });
    map.addSource("clubs", {type:"geojson", data:features(), cluster:true, clusterMaxZoom:10, clusterRadius:isPhone ? 44 : 50});
    var R = ["step", ["get","point_count"], 17, 12, 20.5, 60, 24];
    map.addLayer({id:"cl-shadow", type:"circle", source:"clubs", filter:["has","point_count"],
      paint:{"circle-radius":R, "circle-color":"rgba(9,20,38,.28)", "circle-blur":.5, "circle-translate":[0,2.5]}});
    map.addLayer({id:"cl", type:"circle", source:"clubs", filter:["has","point_count"],
      paint:{"circle-radius":R, "circle-color":"#0d2133", "circle-stroke-width":2, "circle-stroke-color":"rgba(255,255,255,.95)"}});
    map.addLayer({id:"cl-dot", type:"circle", source:"clubs", filter:["has","point_count"],
      paint:{"circle-radius":3.2, "circle-color":"#d9ef3a", "circle-stroke-width":1.5, "circle-stroke-color":"#0d2133", "circle-translate":[9,-10]}});
    map.addLayer({id:"cl-count", type:"symbol", source:"clubs", filter:["has","point_count"],
      layout:{"text-field":["get","point_count_abbreviated"], "text-font":["Noto Sans Bold"], "text-size":["step",["get","point_count"],13,12,14,60,15], "text-allow-overlap":true, "text-ignore-placement":true},
      paint:{"text-color":"#ffffff"}});
    map.addLayer({id:"out", type:"circle", source:"clubs", filter:["all",["!",["has","point_count"]],["!",["get","indoor"]]],
      paint:{"circle-radius":5, "circle-color":"rgba(100,116,139,.55)", "circle-stroke-width":1.5, "circle-stroke-color":"rgba(255,255,255,.9)"}});
    map.addLayer({id:"pin", type:"symbol", source:"clubs", filter:["all",["!",["has","point_count"]],["get","indoor"]],
      layout:{"icon-image":["get","icon"], "icon-allow-overlap":true, "icon-ignore-placement":true, "icon-offset":[0,1]}});

    map.on("click", "cl", function(e){
      var f = e.features[0], src = map.getSource("clubs");
      Promise.resolve(src.getClusterExpansionZoom(f.properties.cluster_id)).then(function(z){
        map.easeTo({center:f.geometry.coordinates, zoom:Math.min(z, 14), duration:reduceMotion ? 0 : 600});
      });
    });
    ["pin","out"].forEach(function(id){
      map.on("click", id, function(e){
        var r = records[e.features[0].properties.i]; if(!r) return;
        if(isPhone){ map.easeTo({center:[r.lon, r.lat], offset:[0, 90], duration:reduceMotion ? 0 : 400}); }  // room for the card under the search bar
        openPopup(r);
      });
    });
    ["cl","pin","out"].forEach(function(id){
      map.on("mouseenter", id, function(){ map.getCanvas().style.cursor = "pointer"; });
      map.on("mouseleave", id, function(){ map.getCanvas().style.cursor = ""; });
    });
    if(!introDone) clubOpacity(0);
    fitAll();
    render();
    map.once("idle", playIntro);
    setTimeout(playIntro, 1800);   // do not wait forever on slow tiles
    if(isPhone){ var at = document.querySelector(".maplibregl-ctrl-attrib.maplibregl-compact-show"); if(at) at.classList.remove("maplibregl-compact-show"); }
  }).catch(function(){ if(records.length) render(); endIntro(); });

  // ---- Search: a state, a ZIP code, clubs by name or alias, then towns ----
  // A hit is a club, or {state} for a state's page, or {more} for "keep typing".
  var hits = [], sel = -1, SHOWN = 6;
  // "St. Louis", "St Louis" and "Saint Louis" are one town. Only before a space, so "st" still finds Stamford.
  function plain(t){
    return t.toLowerCase().replace(/['\u2019.]/g, "").replace(/\bst(?=\s)/g, "saint").replace(/\bft(?=\s)/g, "fort").replace(/\bmt(?=\s)/g, "mount").replace(/[\s\-]+/g, " ");
  }
  function indoorIn(s){ return records.filter(function(r){ return isIndoor(r) && stateOf(r.address) === s; }).length; }
  function stateHits(t){
    var c = t.toUpperCase().trim(), name = t.trim().replace(/[\s,]+/g, " ");
    return Object.keys(STATES).filter(function(s){
      return s === c || (name.length > 3 && STATES[s].toLowerCase().indexOf(name) === 0);
    }).filter(indoorIn).slice(0, 2).map(function(s){ return {state:s}; });
  }
  function searchHits(term){
    var t = plain(term).replace(/^\s+/, ""); if(t.trim().length < 2) return [];
    var a = [], b = [], zip = /^\d{3,5}\s*$/.test(t) ? t.trim() : null;
    var sortIndoorFirst = function(x, y){ return (isIndoor(y) - isIndoor(x)); };
    records.forEach(function(r){
      if(zip){
        var z = (String(r.address || "").match(/\b(\d{5})(?:-\d{4})?\s*$/) || [])[1];
        if(z && z.indexOf(zip) === 0) a.push(r);
        else if(z && z.slice(0, 3) === zip.slice(0, 3)) b.push(r);
        return;
      }
      if(plain(r.name + " " + (r.aliases || []).join(" ")).indexOf(t.trim()) !== -1) a.push(r);
      else if(plain(placeOf(r)).indexOf(t.trim()) !== -1) b.push(r);
    });
    var st = zip ? [] : stateHits(t), clubs = a.sort(sortIndoorFirst).concat(b.sort(sortIndoorFirst));
    // "OH": that state's clubs first, then names with those letters in them
    if(st.length && st[0].state === t.trim().toUpperCase()){
      var there = function(r){ return stateOf(r.address) === st[0].state; };
      clubs = clubs.filter(there).concat(clubs.filter(function(r){ return !there(r); }));
    }
    var out = st.concat(clubs.slice(0, SHOWN - st.length)), left = clubs.length - (SHOWN - st.length);
    if(left > 0) out.push({more:left});
    return out;
  }
  function dotColor(r){ return isIndoor(r) ? acc(r).color : "rgba(100,116,139,.55)"; }
  function jumpTo(r){
    if(r.more) return;
    if(r.state){ window.location.href = statePage(r.state); return; }
    $("results").classList.remove("on"); $("q").value = r.name; $("q").blur();
    if(!map) return;
    map.flyTo({center:[r.lon, r.lat], zoom:13, offset:[0, isPhone ? 90 : 60], duration:reduceMotion ? 0 : 1200, essential:true});
    map.once("moveend", function(){ openPopup(r); });
  }
  function renderResults(){
    var box = $("results");
    if($("q").value.trim().length < 2){ box.classList.remove("on"); box.innerHTML = ""; return; }
    if(!hits.length){
      box.innerHTML = '<div class="res none">' + (records.length ? 'No clubs match. Try a town, a ZIP code, or <a href="/indoor-tennis/">pick a state</a>.' : "Clubs are still loading.") + '</div>';
      box.classList.add("on"); return;
    }
    box.innerHTML = hits.map(function(r, i){
      if(r.more) return '<div class="res none">' + r.more + ' more. Keep typing to narrow it down.</div>';
      if(r.state) return '<div class="res' + (i === sel ? ' sel' : '') + '" role="option" data-i="' + i + '"><span class="rn">Indoor tennis in ' + esc(STATES[r.state]) + '</span><span class="rt">' + indoorIn(r.state) + (indoorIn(r.state) === 1 ? ' club' : ' clubs') + '</span></div>';
      return '<div class="res' + (i === sel ? ' sel' : '') + '" role="option" data-i="' + i + '"><span class="rdot" style="background:' + dotColor(r) + '"></span>'
        + '<span class="rn">' + esc(r.name) + '</span><span class="rt">' + esc(placeOf(r)) + '</span></div>';
    }).join("");
    box.classList.add("on");
    Array.prototype.forEach.call(box.querySelectorAll(".res[data-i]"), function(row){
      row.addEventListener("click", function(){ jumpTo(hits[+row.getAttribute("data-i")]); });
    });
  }
  var qEl = $("q");
  qEl.addEventListener("input", function(){ hits = searchHits(qEl.value); sel = -1; renderResults(); });
  qEl.addEventListener("keydown", function(e){
    if(e.key === "ArrowDown" && hits.length){ sel = Math.min(sel + 1, hits.length - 1 - (hits[hits.length - 1].more ? 1 : 0)); renderResults(); e.preventDefault(); }
    else if(e.key === "ArrowUp" && hits.length){ sel = Math.max(sel - 1, 0); renderResults(); e.preventDefault(); }
    else if(e.key === "Enter" && hits.length){ jumpTo(hits[sel >= 0 ? sel : 0]); }
    else if(e.key === "Escape"){ $("results").classList.remove("on"); }
  });
  document.addEventListener("click", function(e){ if(!e.target.closest(".search")) $("results").classList.remove("on"); });

  // ---- Chips ----
  var chips = document.querySelectorAll(".chip");
  Array.prototype.forEach.call(chips, function(c){
    c.addEventListener("click", function(){
      Array.prototype.forEach.call(chips, function(x){ x.classList.remove("on"); x.setAttribute("aria-pressed", "false"); });
      c.classList.add("on"); c.setAttribute("aria-pressed", "true");
      filter = c.getAttribute("data-f"); render();
    });
  });

  // ---- "Indoor courts near me" ----
  var meMarker = null;
  function locate(){
    if(!map){ toast("The map isn't available in this browser. The app has every club."); return; }
    if(!navigator.geolocation){ toast("Location isn't available here. Search a town instead."); return; }
    if(popup){ popup.remove(); popup = null; }
    toast("Finding indoor courts near you…", 8000);
    navigator.geolocation.getCurrentPosition(function(pos){
      var lat = pos.coords.latitude, lon = pos.coords.longitude;
      if(!meMarker){ var el = document.createElement("div"); el.className = "me"; el.setAttribute("aria-label", "You are here"); meMarker = new maplibregl.Marker({element:el}); }
      meMarker.setLngLat([lon, lat]).addTo(map);
      var indoor = records.filter(isIndoor).map(function(r){ return {r:r, d:miles(lat, lon, r.lat, r.lon)}; }).sort(function(a, b){ return a.d - b.d; });
      var near = indoor.filter(function(x){ return x.d <= 30; });
      var open = near.filter(function(x){ return isYes(x.r); }).length;
      if(near.length){
        map.flyTo({center:[lon, lat], zoom:near[near.length-1].d > 15 ? 9 : 10, duration:reduceMotion ? 0 : 1400, essential:true});
        toast(near.length + (near.length === 1 ? " indoor club" : " indoor clubs") + " within 30 miles" + (open ? ", " + open + " open to non-members" : "") + ".");
      } else if(indoor.length){
        var b = new maplibregl.LngLatBounds([lon, lat], [lon, lat]); b.extend([indoor[0].r.lon, indoor[0].r.lat]);
        map.fitBounds(b, {padding:isPhone ? 60 : {top:160, bottom:80, left:80, right:420}, maxZoom:10, duration:reduceMotion ? 0 : 1400});
        toast("No indoor clubs on the map within 30 miles yet. The nearest is " + indoor[0].r.name + ", " + Math.round(indoor[0].d) + " miles away.", 6500);
      } else {
        map.flyTo({center:[lon, lat], zoom:9, duration:reduceMotion ? 0 : 1400});
        toast("Clubs are still loading. Try again in a moment.");
      }
    }, function(){
      toast("Location is off. You can still browse the map or search a town.");
    }, {enableHighAccuracy:false, timeout:9000, maximumAge:600000});
  }
  $("cta").addEventListener("click", locate);
  $("sheetcta").addEventListener("click", locate);
})();

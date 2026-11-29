/* Jhenaidah Bar Association — CMS console
   Everything on the public site is driven by data/content.json.
   Saving here posts to the server, rewrites the JSON and rebuilds all pages. */
(function () {
  "use strict";

  var AUTH = "jba_auth";
  var app = document.getElementById("adminApp");
  var state = { data: null, view: "dashboard", peopleFilter: "executive", editing: null, dirty: false };

  /* ------------------------------------------------------------ helpers */
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c];
    });
  }
  function toast(msg, ok) {
    var t = document.getElementById("admToast");
    if (!t) return;
    t.textContent = msg;
    t.style.background = ok === false ? "#c0392b" : "#197659";
    t.classList.add("is-on");
    clearTimeout(t._h);
    t._h = setTimeout(function () { t.classList.remove("is-on"); }, 3000);
  }
  function api(path, body) {
    return fetch(path, body ? {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body)
    } : {}).then(function (r) { return r.json(); });
  }

  /* -------------------------------------------------------------- login */
  function loginView() {
    app.innerHTML =
      '<div class="adm-login"><div class="adm-login__card">' +
        '<div class="adm-login__brand"><img src="assets/img/logo.png" alt=""><div>' +
          "<b>Jhenaidah Bar Association</b><span>Admin Console</span></div></div>" +
        "<h1>Content Management</h1>" +
        '<p class="hint">Manage every part of the website from here.</p>' +
        '<form id="admLogin">' +
          '<div class="field"><label>Email</label><input type="email" id="admEmail" value="admin@jba.org" required></div>' +
          '<div class="field"><label>Password</label><input type="password" id="admPass" placeholder="4+ characters" required></div>' +
          '<button class="a-btn" style="width:100%;justify-content:center" type="submit">Sign In</button>' +
        "</form>" +
      "</div></div>";
    document.getElementById("admLogin").addEventListener("submit", function (e) {
      e.preventDefault();
      if (document.getElementById("admPass").value.length < 4) return;
      sessionStorage.setItem(AUTH, "1");
      boot();
    });
  }

  /* ------------------------------------------------------------ sections */
  var NAV = [
    ["dashboard", "Dashboard"], ["settings", "Site Settings"], ["pages", "Pages"],
    ["people", "Committee & Members"], ["notices", "Notices"], ["news", "News"],
    ["events", "Events"], ["staff", "Office Staff"], ["gallery", "Gallery"],
    ["links", "Links & Forms"]
  ];

  var TABLE = {
    people: {
      title: "Committee & Members", key: "people",
      cols: [["id", "ID"], ["name", "Name"], ["role", "Designation"], ["committee", "List"]],
      fields: [["id", "Member ID"], ["name", "Full name"], ["role", "Designation"],
               ["committee", "List", ["executive", "ex", "sub"]],
               ["photo", "Photo file (p01.jpg … p09.jpg)"], ["phone", "Phone"], ["email", "Email"],
               ["blood", "Blood group"], ["zilla", "Zilla"]]
    },
    notices: {
      title: "Notices", key: "notices",
      cols: [["title", "Title"], ["date", "Date"]],
      fields: [["title", "Notice title"], ["date", "Date (YYYY-MM-DD)"], ["desc", "Description", "textarea"]]
    },
    news: {
      title: "News", key: "news",
      cols: [["title", "Title"], ["date", "Date"]],
      fields: [["title", "News title"], ["date", "Date (YYYY-MM-DD)"], ["desc", "Description", "textarea"]]
    },
    events: {
      title: "Events", key: "events",
      cols: [["title", "Title"], ["date", "Event date"]],
      fields: [["title", "Event title"], ["date", "Event date (YYYY-MM-DD)"], ["desc", "Description", "textarea"]]
    },
    staff: {
      title: "Office Staff", key: "office_staff",
      cols: [["name", "Name"], ["role", "Designation"], ["phone", "Phone"]],
      fields: [["name", "Name"], ["role", "Designation"], ["phone", "Phone"]]
    },
    links: {
      title: "Important Links", key: "links",
      cols: [["title", "Title"], ["url", "URL"]],
      fields: [["title", "Title"], ["url", "URL"]]
    },
    forms: {
      title: "Forms Download", key: "forms",
      cols: [["title", "Title"], ["url", "File URL"]],
      fields: [["title", "Title"], ["url", "File URL"]]
    }
  };

  function shell(content, heading) {
    return (
      '<div class="adm">' +
        '<aside class="adm__side">' +
          '<div class="adm__brand"><img src="assets/img/logo.png" alt=""><div><b>Jhenaidah Bar Association</b><span>Admin Console</span></div></div>' +
          '<nav class="adm__nav">' + NAV.map(function (n) {
            return '<a href="#" data-view="' + n[0] + '" class="' + (state.view === n[0] ? "is-active" : "") + '">' + n[1] + "</a>";
          }).join("") + "</nav>" +
          '<div class="adm__sidefoot">Content CMS</div>' +
        "</aside>" +
        '<div class="adm__main">' +
          '<div class="adm__top"><h1>' + esc(heading) + "</h1>" +
            '<div class="actions">' +
              '<button class="a-btn" id="admPublish">Publish changes</button>' +
              '<a class="a-btn a-btn--ghost" href="index.html" target="_blank">View website</a>' +
              '<button class="a-btn a-btn--ghost" id="admLogout">Logout</button>' +
            "</div></div>" +
          '<div class="adm__content">' + content + "</div>" +
        "</div>" +
      "</div>" +
      '<div class="adm-modal" id="admModal"><div class="adm-modal__box">' +
        '<div class="adm-modal__head"><h3 id="admModalTitle">Edit</h3><button class="adm-x" id="admModalX">&times;</button></div>' +
        '<div class="adm-modal__body" id="admModalBody"></div>' +
        '<div class="adm-modal__foot"><button class="a-btn a-btn--ghost" id="admCancel">Cancel</button>' +
        '<button class="a-btn" id="admSave">Save</button></div>' +
      "</div></div>" +
      '<div class="adm-toast" id="admToast"></div>'
    );
  }

  function dashboard() {
    var d = state.data;
    var cards = [
      ["Members", d.people.filter(function (p) { return p.committee === "executive"; }).length],
      ["Notices", d.notices.length], ["News", d.news.length], ["Events", d.events.length],
      ["Gallery images", d.gallery.length]
    ];
    return '<div class="adm-note">Every section of the website is editable here. Press <b>Publish changes</b> after editing — the pages are rebuilt so all visitors see the update.</div>' +
      '<div class="adm-cards">' + cards.map(function (c) {
        return '<div class="adm-card"><b>' + c[1] + "</b><span>" + c[0] + "</span></div>";
      }).join("") + "</div>" +
      '<div class="adm-panel"><div class="adm-panel__head"><h2>Quick actions</h2></div>' +
      '<div style="padding:16px;display:flex;gap:10px;flex-wrap:wrap">' +
        ["pages", "people", "notices", "news", "events", "gallery"].map(function (v) {
          return '<button class="a-btn a-btn--ghost" data-goto="' + v + '">' + (NAV.filter(function (n) { return n[0] === v; })[0] || ["", v])[1] + "</button>";
        }).join("") +
      "</div></div>";
  }

  function settingsView() {
    var s = state.data.settings;
    var fields = [["name", "Association name"], ["name_bn", "Name (Bangla)"], ["established", "Established"],
                  ["address", "Address"], ["phone", "Phone"], ["email", "E-mail"], ["website", "Website"],
                  ["hours", "Office hours"], ["year", "Copyright year"]];
    var counterRows = state.data.counters.map(function (c, i) {
      return '<div class="grid2" style="grid-template-columns:2fr 1fr;gap:10px;margin-bottom:8px">' +
        '<input type="text" data-counter="' + i + '" data-f="label" value="' + esc(c.label) + '">' +
        '<input type="text" data-counter="' + i + '" data-f="value" value="' + esc(c.value) + '"></div>';
    }).join("");
    return '<div class="adm-panel"><div class="adm-panel__head"><h2>Site settings</h2>' +
      '<button class="a-btn" id="saveSettings">Save settings</button></div><div style="padding:18px">' +
      '<div class="grid2">' + fields.map(function (f) {
        return '<div class="field"><label>' + f[1] + '</label><input type="text" data-s="' + f[0] + '" value="' + esc(s[f[0]] || "") + '"></div>';
      }).join("") + "</div>" +
      '<div class="field"><label>Ticker text (Exclusive bar)</label><input type="text" data-s="eyebrow" value="' + esc(state.data.eyebrow || "") + '"></div>' +
      "</div></div>" +
      '<div class="adm-panel" style="margin-top:18px"><div class="adm-panel__head"><h2>Home page counters</h2>' +
      '<button class="a-btn a-btn--sm" id="saveCounters">Save counters</button></div><div style="padding:18px">' +
      '<div style="display:grid;grid-template-columns:2fr 1fr;gap:10px;font-size:12px;color:#7b8b93;margin-bottom:6px"><span>Label</span><span>Value</span></div>' +
      counterRows + "</div></div>";
  }

  function pagesView() {
    var pages = state.data.pages;
    var order = ["about", "history", "mission", "constitution", "activities", "library",
                 "finance-department", "cultural-department", "sports-department"];
    return '<div class="adm-note">These are the text pages (About, History, Mission, departments…). Content accepts simple HTML — &lt;p&gt;, &lt;h2&gt;, &lt;ul&gt;.</div>' +
      '<div class="adm-panel"><div class="adm-panel__head"><h2>Pages</h2></div>' +
      '<table class="adm-table"><thead><tr><th>Page</th><th>Heading</th><th style="text-align:right">Action</th></tr></thead><tbody>' +
      order.map(function (k) {
        var p = pages[k] || { title: k, body: "" };
        return "<tr><td>" + esc(k) + "</td><td>" + esc(p.title || "") + "</td>" +
          '<td><div class="row-actions"><button class="a-btn a-btn--sm a-btn--ghost" data-page="' + k + '">Edit</button></div></td></tr>';
      }).join("") + "</tbody></table></div>";
  }

  function tableView(key) {
    var conf = TABLE[key];
    var rows = state.data[conf.key];
    if (key === "people") {
      rows = rows.filter(function (p) { return p.committee === state.peopleFilter; });
    }
    var head = conf.cols.map(function (c) { return "<th>" + c[1] + "</th>"; }).join("") +
      '<th style="text-align:right">Actions</th>';
    var body = rows.length ? rows.map(function (r) {
      var idx = state.data[conf.key].indexOf(r);
      var cells = conf.cols.map(function (c) {
        if (key === "people" && c[0] === "name") {
          return '<td><img src="assets/img/people/' + esc(r.photo || "p01.jpg") + '" alt=""> ' + esc(r[c[0]]) + "</td>";
        }
        return "<td>" + esc(r[c[0]]) + "</td>";
      }).join("");
      return "<tr>" + cells + '<td><div class="row-actions">' +
        '<button class="a-btn a-btn--sm a-btn--ghost" data-edit="' + idx + '">Edit</button>' +
        '<button class="a-btn a-btn--sm a-btn--danger" data-del="' + idx + '">Delete</button>' +
        "</div></td></tr>";
    }).join("") : '<tr><td colspan="' + (conf.cols.length + 1) + '" class="adm-empty">No records yet</td></tr>';

    var filterBar = key === "people"
      ? '<div style="padding:12px 16px;border-bottom:1px solid #eef2f4;display:flex;gap:8px">' +
        [["executive", "Executive Committee"], ["ex", "Ex Executive"], ["sub", "Sub Committee"]].map(function (f) {
          return '<button class="a-btn a-btn--sm ' + (state.peopleFilter === f[0] ? "" : "a-btn--ghost") +
            '" data-filter="' + f[0] + '">' + f[1] + "</button>";
        }).join("") + "</div>"
      : "";

    return '<div class="adm-panel"><div class="adm-panel__head"><h2>' + conf.title + " (" + rows.length + ")</h2>" +
      '<button class="a-btn" data-add>+ Add new</button></div>' + filterBar +
      '<table class="adm-table"><thead><tr>' + head + "</tr></thead><tbody>" + body + "</tbody></table></div>";
  }

  function galleryView() {
    var imgs = state.data.gallery;
    return '<div class="adm-note">Images are served from <code>assets/img/</code>. Add the file name (e.g. <code>slide-4.jpg</code>) — upload a new file to that folder to use it.</div>' +
      '<div class="adm-panel"><div class="adm-panel__head"><h2>Photo gallery (' + imgs.length + ")</h2>" +
      '<button class="a-btn" id="addImage">+ Add image</button></div><div style="padding:18px">' +
      '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:14px">' +
      imgs.map(function (im, i) {
        return '<figure style="margin:0;border:1px solid #e3e8ec;border-radius:6px;overflow:hidden">' +
          '<img src="assets/img/' + esc(im) + '" style="width:100%;height:100px;object-fit:cover;display:block">' +
          '<figcaption style="padding:8px;font-size:12px;color:#5b6b74;display:flex;justify-content:space-between;gap:6px;align-items:center">' +
          '<span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap">' + esc(im) + "</span>" +
          '<button class="a-btn a-btn--sm a-btn--danger" data-imgdel="' + i + '">×</button></figcaption></figure>';
      }).join("") + "</div></div></div>";
  }

  function linksView() {
    return tableView("links") + '<div style="height:18px"></div>' + tableView("forms");
  }

  /* --------------------------------------------------------------- render */
  function renderApp() {
    if (!sessionStorage.getItem(AUTH)) { loginView(); return; }
    document.body.classList.add("admin-body");
    var heading = "Dashboard", content = "";
    if (state.view === "dashboard") content = dashboard();
    else if (state.view === "settings") { heading = "Site Settings"; content = settingsView(); }
    else if (state.view === "pages") { heading = "Pages"; content = pagesView(); }
    else if (state.view === "gallery") { heading = "Gallery"; content = galleryView(); }
    else if (state.view === "links") { heading = "Links & Forms"; content = linksView(); }
    else if (TABLE[state.view]) { heading = TABLE[state.view].title; content = tableView(state.view); }
    app.innerHTML = shell(content, heading);
    bind();
  }

  /* --------------------------------------------------------------- events */
  function bind() {
    app.querySelectorAll("[data-view]").forEach(function (a) {
      a.addEventListener("click", function (e) { e.preventDefault(); state.view = a.dataset.view; renderApp(); });
    });
    app.querySelectorAll("[data-goto]").forEach(function (b) {
      b.addEventListener("click", function () { state.view = b.dataset.goto; renderApp(); });
    });
    app.querySelectorAll("[data-filter]").forEach(function (b) {
      b.addEventListener("click", function () { state.peopleFilter = b.dataset.filter; renderApp(); });
    });
    var lo = document.getElementById("admLogout");
    if (lo) lo.addEventListener("click", function () { sessionStorage.removeItem(AUTH); renderApp(); });

    var pub = document.getElementById("admPublish");
    if (pub) pub.addEventListener("click", publish);

    var add = app.querySelector("[data-add]");
    if (add) add.addEventListener("click", function () { openEditor(null); });
    app.querySelectorAll("[data-edit]").forEach(function (b) {
      b.addEventListener("click", function () { openEditor(Number(b.dataset.edit)); });
    });
    app.querySelectorAll("[data-del]").forEach(function (b) {
      b.addEventListener("click", function () {
        var arr = state.data[TABLE[state.view].key];
        var rec = arr[Number(b.dataset.del)];
        if (!confirm("Delete “" + (rec.name || rec.title) + "”?")) return;
        arr.splice(Number(b.dataset.del), 1);
        renderApp();
        toast("Deleted — press Publish changes to apply.");
      });
    });
    app.querySelectorAll("[data-page]").forEach(function (b) {
      b.addEventListener("click", function () { openPageEditor(b.dataset.page); });
    });

    var ss = document.getElementById("saveSettings");
    if (ss) ss.addEventListener("click", function () {
      document.querySelectorAll("[data-s]").forEach(function (el) {
        state.data.settings[el.dataset.s] = el.value.trim();
      });
      state.data.eyebrow = document.querySelector('[data-s="eyebrow"]').value.trim();
      toast("Settings saved locally — press Publish changes.");
    });
    var sc = document.getElementById("saveCounters");
    if (sc) sc.addEventListener("click", function () {
      document.querySelectorAll("[data-counter]").forEach(function (el) {
        var i = Number(el.dataset.counter);
        state.data.counters[i] = state.data.counters[i] || {};
        state.data.counters[i][el.dataset.f] = el.value.trim();
      });
      toast("Counters saved locally — press Publish changes.");
    });
    var ai = document.getElementById("addImage");
    if (ai) ai.addEventListener("click", function () {
      var name = prompt("Image file name in assets/img/", "news-1.jpg");
      if (!name) return;
      state.data.gallery.push(name.trim());
      renderApp();
      toast("Added — press Publish changes.");
    });
    app.querySelectorAll("[data-imgdel]").forEach(function (b) {
      b.addEventListener("click", function () {
        state.data.gallery.splice(Number(b.dataset.imgdel), 1);
        renderApp();
        toast("Removed — press Publish changes.");
      });
    });
  }

  /* ---------------------------------------------------------------- modal */
  function openEditor(index) {
    var conf = TABLE[state.view];
    var arr = state.data[conf.key];
    var rec = index === null ? {} : arr[index];
    var body = conf.fields.map(function (f) {
      var val = rec[f[0]] == null ? "" : rec[f[0]];
      if (f[2] === "textarea") {
        return '<div class="field"><label>' + f[1] + '</label><textarea rows="3" data-f="' + f[0] + '">' + esc(val) + "</textarea></div>";
      }
      if (Array.isArray(f[2])) {
        return '<div class="field"><label>' + f[1] + '</label><select data-f="' + f[0] + '">' +
          f[2].map(function (o) {
            return '<option value="' + o + '"' + (val === o ? " selected" : "") + ">" +
              ({ executive: "Executive Committee", ex: "Ex Executive Committee", sub: "Sub Committee" }[o] || o) + "</option>";
          }).join("") + "</select></div>";
      }
      return '<div class="field"><label>' + f[1] + '</label><input type="text" data-f="' + f[0] + '" value="' + esc(val) + '"></div>';
    }).join("");
    showModal((index === null ? "Add" : "Edit") + " — " + conf.title, '<div class="grid2">' + body + "</div>", function () {
      var out = {};
      document.querySelectorAll("#admModalBody [data-f]").forEach(function (el) { out[el.dataset.f] = el.value.trim(); });
      if (!out.name && !out.title) { alert("Please fill the name/title."); return; }
      if (conf.key === "people" && !out.committee) out.committee = state.peopleFilter;
      if (index === null) arr.push(out); else arr[index] = out;
      closeModal(); renderApp();
      toast("Saved — press Publish changes to apply.");
    });
  }

  function openPageEditor(key) {
    var p = state.data.pages[key] || { title: key, body: "" };
    var body =
      '<div class="field"><label>Page heading</label><input type="text" id="pgTitle" value="' + esc(p.title) + '"></div>' +
      '<div class="field"><label>Body (HTML allowed)</label><textarea id="pgBody" rows="16" style="font-family:ui-monospace,Menlo,monospace;font-size:13px">' + esc(p.body) + "</textarea></div>";
    showModal("Edit page — " + key, body, function () {
      state.data.pages[key] = {
        title: document.getElementById("pgTitle").value.trim(),
        body: document.getElementById("pgBody").value
      };
      closeModal(); renderApp();
      toast("Page saved — press Publish changes.");
    });
  }

  function showModal(title, body, onSave) {
    document.getElementById("admModalTitle").textContent = title;
    document.getElementById("admModalBody").innerHTML = body;
    document.getElementById("admModal").classList.add("is-open");
    document.getElementById("admSave").onclick = onSave;
  }
  function closeModal() { document.getElementById("admModal").classList.remove("is-open"); }
  document.addEventListener("click", function (e) {
    if (e.target && ["admCancel", "admModalX", "admModal"].indexOf(e.target.id) > -1) closeModal();
  });

  /* -------------------------------------------------------------- publish */
  function publish() {
    var btn = document.getElementById("admPublish");
    if (btn) { btn.disabled = true; btn.textContent = "Publishing…"; }
    api("/api/save", state.data).then(function (r) {
      if (r && r.ok) {
        toast("Published — all pages rebuilt.");
      } else {
        toast("Publish failed: " + ((r && r.error) || "server error"), false);
      }
    }).catch(function () {
      toast("Publish failed — server not reachable.", false);
    }).then(function () {
      if (btn) { btn.disabled = false; btn.textContent = "Publish changes"; }
    });
  }

  /* ----------------------------------------------------------------- boot */
  function boot() {
    api("/api/content").then(function (d) {
      state.data = d && d.settings ? d : (window.CONTENT || {});
      renderApp();
    }).catch(function () {
      state.data = window.CONTENT || {};
      renderApp();
    });
  }
  boot();
})();

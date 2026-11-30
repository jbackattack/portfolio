// The pages on the site, shared by several tests.
// If you add a page to the site, add it here and the smoke tests pick it up.
module.exports = [
  { path: "/", title: /Jeremy/, heading: /source the teams and tools/i },
  { path: "/work", title: /Work/, heading: "Work" },
  { path: "/about", title: /About/, heading: /deliver/i },
  { path: "/resume", title: /Resume/, heading: /Jeremy B\. Back/ },
  { path: "/contact", title: /Contact/, heading: "Contact" },
  { path: "/work/agents", title: /AI test agents/, heading: "AI test agents" },
  { path: "/work/wreath", title: /Wreath/, heading: /wreath sale app/i },
];

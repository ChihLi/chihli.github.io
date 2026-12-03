---
layout: archive
title: "CV"
permalink: /cv/
author_profile: true
redirect_from:
  - /resume
# Update this line whenever you replace files/cv_sung.pdf
cv_updated: "December 2026"
---

{% assign cv_file = "/files/cv_sung.pdf" %}

<style>
.page__title {
  display: none;
}

.cv-header {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  margin: 0.4em 0 1.2em;
  padding: 1.3em 1.5em;
  border: 1px solid #DCE8E2;
  border-left: 4px solid #18453B;
  border-radius: 10px;
  background: #F4F8F6;
}

.cv-header h1 {
  margin: 0 !important;
  padding: 0 !important;
  border: none !important;
  font-size: 1.6em !important;
}

.cv-header h1:after {
  display: none !important;
}

.cv-updated {
  margin: 0.25em 0 0;
  color: #5d666b;
  font-size: 0.85em;
}

.cv-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

.archive a.cv-btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 0.55em 1.1em;
  border: 1px solid #18453B;
  border-radius: 8px;
  font-size: 0.88em;
  font-weight: 600;
  text-decoration: none;
  transition: background 0.15s ease, color 0.15s ease;
}

.archive a.cv-btn--primary {
  background: #18453B;
  color: #fff;
}

.archive a.cv-btn--primary:hover {
  background: #0f2e27;
  color: #fff;
}

.archive a.cv-btn--secondary {
  background: #fff;
  color: #18453B;
}

.archive a.cv-btn--secondary:hover {
  background: #18453B;
  color: #fff;
}

.cv-glance {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 12px;
  margin-bottom: 1.4em;
}

.archive a.cv-stat {
  display: block;
  padding: 0.9em 1em;
  border: 1px solid #DCE8E2;
  border-radius: 10px;
  background: #fff;
  color: inherit;
  text-decoration: none;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.archive a.cv-stat:hover {
  border-color: #b9d1c6;
  box-shadow: 0 6px 18px rgba(15, 46, 39, 0.07);
}

.cv-stat__value {
  display: block;
  color: #18453B;
  font-family: "Source Serif 4", Georgia, serif;
  font-size: 1.3em;
  font-weight: 700;
  line-height: 1.2;
}

.cv-stat__label {
  display: block;
  margin-top: 2px;
  color: #5d666b;
  font-size: 0.78em;
  line-height: 1.35;
}

.cv-viewer {
  overflow: hidden;
  border: 1px solid #DCE8E2;
  border-radius: 10px;
  background: #f6f7f7;
  box-shadow: 0 6px 18px rgba(15, 46, 39, 0.06);
}

.cv-viewer iframe {
  display: block;
  width: 100%;
  height: 85vh;
  min-height: 640px;
  border: 0;
}

.cv-mobile-note {
  display: none;
  color: #5d666b;
  font-size: 0.9em;
}

@media (max-width: 1100px) {
  .cv-glance {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 768px) {
  /* phone browsers handle embedded PDFs poorly; the buttons open it instead */
  .cv-viewer {
    display: none;
  }

  .cv-mobile-note {
    display: block;
  }
}
</style>

<div class="cv-header">
  <div>
    <h1>Curriculum Vitae</h1>
    <p class="cv-updated">Last updated: {{ page.cv_updated }}</p>
  </div>
  <div class="cv-actions">
    <a class="cv-btn cv-btn--primary" href="{{ cv_file }}" download="Chih-Li_Sung_CV.pdf"><i class="fas fa-download" aria-hidden="true"></i> Download PDF</a>
    <a class="cv-btn cv-btn--secondary" href="{{ cv_file }}" target="_blank" rel="noopener"><i class="fas fa-external-link-alt" aria-hidden="true"></i> Open in new tab</a>
  </div>
</div>

<div class="cv-glance">
  <a class="cv-stat" href="/publications/">
    <span class="cv-stat__value">{{ site.publications | size }}</span>
    <span class="cv-stat__label">journal publications{% assign n_pre = site.submitted | size %}{% if n_pre > 0 %} + {{ n_pre }} preprint{% if n_pre > 1 %}s{% endif %}{% endif %}</span>
  </a>
  <a class="cv-stat" href="/talks/">
    <span class="cv-stat__value">{{ site.talks | size }}</span>
    <span class="cv-stat__label">talks &amp; presentations</span>
  </a>
  <a class="cv-stat" href="/portfolio/">
    <span class="cv-stat__value">NSF CAREER</span>
    <span class="cv-stat__label">Award, 2024</span>
  </a>
  <a class="cv-stat" href="/biography/">
    <span class="cv-stat__value">Georgia Tech</span>
    <span class="cv-stat__label">Ph.D., Industrial Engineering, 2018</span>
  </a>
</div>

<p class="cv-mobile-note">Use the buttons above to view or download the full CV.</p>

<div class="cv-viewer">
  <iframe src="{{ cv_file }}#view=FitH&amp;toolbar=0&amp;navpanes=0" title="Curriculum vitae of Chih-Li Sung (PDF)" loading="lazy"></iframe>
</div>

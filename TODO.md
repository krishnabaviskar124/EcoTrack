# TODO — Advisor UI Rewrite (frontend-only)

- [ ] Rewrite `templates/dashboard/advisor.html` markup to a premium responsive SaaS layout using Bootstrap 5 grid + equal-height glass cards.
      - [ ] Preserve all Django template tags/variables/loops/conditions.
      - [ ] Preserve all `{% url %}` routes.
      - [ ] Preserve advisor JS hooks (`.advisor-ring`, `.advisor-score-ring-bar`, `.advisor-ring-data[data-percent]`, `.advisor-glass-card`, etc.).
- [ ] Update `static/css/styles.css` to polish advisor page visuals (glassmorphism, spacing, typography hierarchy, smooth hover animations, responsive tweaks, equal-height).
- [ ] Run `python manage.py check` and fix any template errors if they appear.


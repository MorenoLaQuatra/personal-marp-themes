---
marp: true
paginate: true
header: 'unikore-courses theme'
footer: 'Highlighter demo'
theme: unikore-courses
---

# Inline Highlighter

<div class="definition">

Wrap text in a `span` with `class="highlight"`. The default is yellow.

<span class="highlight">Be the owner of your work and use AI to **augment your understanding**, not to replace it.</span>

Markdown emphasis keeps working inside the highlight.

</div>

---

## Color Variants

<div class="example">

<span class="highlight">highlight (default yellow)</span>

<span class="highlight highlight-green">highlight-green</span>

<span class="highlight highlight-blue">highlight-blue</span>

<span class="highlight highlight-pink">highlight-pink</span>

<span class="highlight highlight-orange">highlight-orange</span>

<span class="highlight highlight-gray">highlight-gray</span>

</div>

---

## Wrapping Across Lines

<div class="note">

<span class="highlight highlight-blue">A highlighted sentence that is long enough to wrap onto a second line keeps its padding and rounded corners on every line fragment, because the theme sets box-decoration-break to clone.</span>

</div>

---

## Warning and Tables

<div class="warning">

Use `warning` for what must not be missed.

</div>

| Model | Layers | Width |
|---|---:|---:|
| Small | 6 | 512 |
| Large | 12 | 768 |

<div class="table-left">

| Alignment | Class |
|---|---|
| Left | `table-left` |

</div>

```python
def greet(name):
    return f"Hello, {name}"
```

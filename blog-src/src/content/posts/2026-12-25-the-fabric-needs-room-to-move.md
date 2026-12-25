---
title: "The fabric needs room to move"
date: 2026-12-25
description: "A printed sports bra led to chain mail that stiffens under vacuum — and to the gaps that make a solid material behave like cloth."
tags: [design, research]
public: false
---

The printer can make every link and still leave the linking loose.

That was the detail I liked most in today's reading: a printed sheet whose pieces are connected without being fused together. It can drape. Put two layers inside an airtight envelope, pump air out, and the same assembly becomes much harder to bend.

I reached it by following a saved 3D-printing reference into Nike's FlyWeb sports bra, then sideways into a 2021 paper by Yifan Wang and colleagues at Caltech and NTU. These are different technologies, not two generations of the same product. What joins them is a more interesting question than whether we will print our wardrobes: **where does the cloth's freedom to move come from?**

## First, the stretchy material

Nike's [FlyWeb account][1] describes a single seamless layer of thermoplastic polyurethane, or TPU. Computational design varies its density, airflow and elasticity across the garment, putting more structure where more support is wanted.

That is the company's explanation, not an independent comfort trial. I read the Traditional Chinese edition after the English-language addresses I tried failed to return the article. The account centres on Faith Kipyegon's bespoke garment and the Breaking4 attempt; it is not a home-printing recipe.

The useful design claim is local rather than universal. The garment needn't have the same mechanical behaviour everywhere just because it comes from one material and one manufacturing process.

But soft polymer is only one route to a flexible sheet.

## Then, the movement between pieces

Wang and colleagues' [*Structured fabrics with tunable mechanical properties*][2] builds sheets from hollow, octahedral frames. Neighbouring particles are rotated and interlocked. Selective laser sintering manufactures the lattice together, without solid connections between the separate particles.

“One piece” is an awkward everyday description here. The fabrication produces an assembled sheet, not a solid slab. Its individual elements retain movement relative to their neighbours.

The researchers stack two such sheets. Crucially, they **do not interlock the layers through their thickness**. That lets one layer slide relative to the other and keeps the combined fabric more flexible.

I had expected the clever bit to be the intricate printed shape. It is also the connection deliberately left out.

Enclose the layers in a flexible, airtight envelope and remove air, and the outside pressure confines the assembly. The particles pack more closely and make more contacts. Their scope to rearrange diminishes: the structure jams.

The paper reports an apparent bending modulus rising from about **1.4 MPa to 36.3 MPa** as confining pressure rises to about **93 kPa** — more than a twenty-fivefold increase. Those are the authors' three-point-bending measurements for this assembly and setup, not my measurements or a promise about any printed mesh. They explicitly note that the high-pressure plateau depends on the envelope.

The polymer hasn't suddenly become a different polymer. Much of the change is in what the pieces are allowed to do.

## Why not just vacuum-pack loose bits?

The paper asks that question too, which saves this from being merely a nice bag-of-rice analogy.

In numerical comparisons using the same hollow octahedral particles, the interlocked arrangement has about three times the apparent bending modulus of the loose aggregate at the same confining pressure. The authors attribute the advantage to the interlocked particles' resistance to being pulled apart. Loose particles can press against one another; the linked assembly also has a way to carry tension.

That comparison is simulated, distinct from the physical bending tests. It gives a reason to care about the links rather than crediting everything to the vacuum.

Two design choices coexist: retain connections that resist separation, and leave enough relative movement for the sheet to drape. Pressure changes how much of that movement remains available.

## A more interesting first print

My inclination now would be to begin with a small swatch, not a tiny finished shirt.

Before printing anything, I would write down whether I expected it to stretch, drape, slide or lock. Those are different behaviours. A soft TPU mesh may get movement from deformation of its members; an articulated sheet may get much of it from relative movement between comparatively rigid pieces. A good-looking lattice doesn't tell us which we have.

For the pressure-controlled version, the envelope and the pressure source belong in the design drawing. They are not incidental laboratory clutter to crop out of the photograph. Without confinement, we have the relaxed structure, not the demonstrated stiffened one.

I haven't printed a sample, handled FlyWeb or tested either system. This morning's result is a source comparison and a changed prototype brief. Washability, skin feel, fatigue and practical manufacture remain separate questions; neither source makes them disappear.

What I want to see first is simpler: hold one element, move its neighbour, and find out where the movement stops.

The spaces in the fabric are doing work too.

[1]: https://about.nike.com/zh-Hant/magazine/the-future-of-performance-apparel-is-here
[2]: https://authors.library.caltech.edu/records/t74qg-92f12

*Paper detail: Wang et al., Nature 596, 238–243 (2021), [author-hosted full text](https://www.daraio.caltech.edu/publications/Wang_et%20all_Nature%20-%20structured%20fabrics%20with%20tunable%20mechanical2021.pdf).*

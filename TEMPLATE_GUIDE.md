# InDesign Template Creation Guide

This guide will walk you through creating an IDML template file for the flyer generator.

## 📋 What You'll Create

A simple flyer template with:
- Text frames for headline, subheadline, body text, and call-to-action
- Image frame for a main visual
- XML tags to enable programmatic content replacement

## 🎨 Step-by-Step Instructions

### Step 1: Create New Document

1. **Open Adobe InDesign**
2. **Create a new document**:
   - `File > New > Document`
   - **Intent**: Print
   - **Page Size**: A4 (210mm × 297mm) or Letter (8.5" × 11")
   - **Orientation**: Portrait
   - **Pages**: 1
   - **Margins**: 12mm (or 0.5") all around
   - Click **Create**

### Step 2: Add Text Frames

Create four text frames for your content:

#### Headline Frame
1. Select the **Type Tool** (T)
2. Draw a text frame near the top:
   - Width: ~180mm (or 7.5")
   - Height: ~30mm (or 1.25")
3. Type placeholder text: "Your Headline Here"
4. Format:
   - Font: Bold, large size (e.g., 48pt)
   - Alignment: Center

#### Subheadline Frame
1. Draw another text frame below the headline:
   - Width: ~180mm (or 7.5")
   - Height: ~20mm (or 0.8")
2. Type: "Your Subheadline Here"
3. Format:
   - Font: Medium weight (e.g., 24pt)
   - Alignment: Center

#### Body Text Frame
1. Draw a larger text frame in the middle area:
   - Width: ~180mm (or 7.5")
   - Height: ~100mm (or 4")
2. Type: "Your body text goes here. This is where you'll add the main content of your flyer."
3. Format:
   - Font: Regular weight (e.g., 12pt)
   - Alignment: Left or Justified

#### Call-to-Action Frame
1. Draw a text frame near the bottom:
   - Width: ~80mm (or 3.5")
   - Height: ~15mm (or 0.6")
2. Type: "Call to Action"
3. Format:
   - Font: Bold (e.g., 18pt)
   - Alignment: Center
   - Optional: Add a colored background

### Step 3: Add Image Frame

1. Select the **Rectangle Frame Tool** (F)
2. Draw a rectangle for the main image:
   - Position: Top or middle of the page
   - Size: ~180mm × 120mm (or 7.5" × 5")
3. Optional: Place a placeholder image:
   - `File > Place`
   - Select `assets/placeholder.png`
   - Click inside the frame

### Step 4: Set Up XML Structure (CRITICAL!)

This is the most important step for enabling programmatic content replacement.

**Important**: You must create tags BEFORE you can assign them to frames!

#### Part A: Create the Tags

1. **Open the Tags panel**:
   - `Window > Utilities > Tags`
   - A "Tags" panel will appear

2. **Create all 5 tags**:
   - Click the **New Tag** button (+ icon at bottom of Tags panel)
   - Or: Click panel menu (≡) → `New Tag`

3. **Create these tags one by one**:
   - Name: `headline` → Click OK
   - Name: `subheadline` → Click OK
   - Name: `body` → Click OK
   - Name: `cta` → Click OK
   - Name: `main_image` → Click OK

After this step, your **Tags panel** should show all 5 tags.

#### Part B: Apply Tags to Frames

Now assign each tag to its corresponding frame:

1. **Tag the Headline Frame**:
   - **Select** the headline text frame (use Selection Tool - V, not Type Tool - T)
   - In the **Tags panel**, click on `headline`
   - The frame is now tagged!

   Alternative methods:
   - Right-click frame → `Tag Frame` → Select `headline`
   - Or drag the tag onto the frame in the Structure panel

2. **Tag the Subheadline Frame**:
   - Select the subheadline text frame
   - Click `subheadline` in Tags panel

3. **Tag the Body Frame**:
   - Select the body text frame
   - Click `body` in Tags panel

4. **Tag the CTA Frame**:
   - Select the CTA text frame
   - Click `cta` in Tags panel

5. **Tag the Image Frame**:
   - Select the image frame (the rectangle frame, not any image inside)
   - Click `main_image` in Tags panel

#### Part C: Verify XML Structure

1. **Open Structure panel**: `View > Structure > Show Structure`

2. Your Structure panel should now show:
```
Root
├── headline
├── subheadline
├── body
├── cta
└── main_image
```

3. Each tagged element should appear with a small icon indicating its type (text frame or rectangle frame)

**If you don't see all 5 tags under Root, go back and make sure each frame is properly tagged!**

### Step 5: Add Styling (Optional)

Make your template visually appealing:

1. **Colors**:
   - Add background colors to frames
   - Use brand colors if available
   
2. **Fonts**:
   - Choose professional fonts
   - Ensure consistency
   
3. **Layout**:
   - Align elements properly
   - Use guides for precision
   - Maintain visual hierarchy

### Step 6: Export as IDML

1. **Save your work first**:
   - `File > Save As`
   - Name: `flyer_template.indd`
   - Location: Your choice

2. **Export as IDML**:
   - `File > Export`
   - Format: **InDesign Markup (IDML)**
   - Name: `minimal_flyer_template.idml`
   - Location: `templates/` folder in your project
   - Click **Save**

### Step 7: Verify the Template

1. **Close the IDML file** in InDesign
2. **Reopen it**:
   - `File > Open`
   - Select `templates/minimal_flyer_template.idml`
3. **Verify**:
   - All text appears correctly
   - Image is in place
   - XML structure is intact (`View > Structure > Show Structure`)

## ✅ Template Checklist

Before using your template with the Python script, verify:

- [ ] Document is A4 or Letter size
- [ ] All four text frames are created (headline, subheadline, body, cta)
- [ ] Image frame is created
- [ ] XML Structure panel shows all tagged elements
- [ ] Tags are named correctly: `headline`, `subheadline`, `body`, `cta`, `main_image`
- [ ] File is exported as IDML format
- [ ] File is saved in `templates/minimal_flyer_template.idml`
- [ ] Template can be reopened without errors

## 🎯 XML Tagging Tips

### Why XML Tags Matter
XML tags are how SimpleIDML identifies which elements to modify. Without proper tagging, the Python script cannot find and replace content.

### Common Mistakes
1. **Forgetting to tag elements** - Every frame you want to modify must be tagged
2. **Wrong tag names** - Tag names must match exactly what the script expects
3. **Not saving as IDML** - The script needs IDML format, not INDD

### Advanced Tagging
For more complex templates, you can:
- Create nested XML structures
- Tag individual paragraphs or words
- Use attributes for additional metadata

## 🔍 Troubleshooting

### "Structure panel is empty"
- Make sure you've tagged at least one element
- Try: `View > Structure > Show Tagged Frames`

### "Can't tag the frame"
- Ensure the frame is selected (not the text inside)
- Use the Selection Tool (V), not the Type Tool (T)

### "Tags disappeared after export"
- This shouldn't happen with IDML
- Verify you're exporting as IDML, not PDF or other formats

### "Python script can't find tags"
- Check tag names match exactly (case-sensitive)
- Verify XML structure in InDesign before exporting

## 📚 Next Steps

Once your template is created:

1. **Test it manually**: Open the IDML file to ensure it works
2. **Run the Python script**: `python src/generate_flyer.py`
3. **Verify output**: Open the generated file in InDesign
4. **Iterate**: Refine your template based on results

## 🎨 Template Design Ideas

### Simple Flyer
- Clean, minimal design
- Large headline area
- Single main image
- Clear call-to-action

### Event Poster
- Bold, eye-catching headline
- Event details in body
- Date/time/location prominent
- Ticket/registration CTA

### Business Card
- Smaller document size (3.5" × 2")
- Name, title, contact info
- Logo placement
- Professional styling

---

**Need Help?** Refer to [Adobe's InDesign XML documentation](https://helpx.adobe.com/indesign/using/xml.html) for more details on XML structure.

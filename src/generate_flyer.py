#!/usr/bin/env python3
"""
IDML Flyer Generator - Minimal Template Approach

This script demonstrates generating InDesign IDML files programmatically
using the SimpleIDML library. It uses a minimal skeleton template and
programmatically modifies text content and images.

Approach:
1. Load minimal IDML template (created in InDesign with tagged frames)
2. Validate template structure
3. Modify text content in tagged frames
4. Replace images in tagged frames
5. Save generated IDML file

Usage:
    python src/generate_flyer.py

Requirements:
    - Minimal template with XML-tagged frames: headline, subheadline, body, cta, main_image
    - See plan for template creation instructions
"""

import os
import sys
import shutil
import tempfile
import zipfile
from pathlib import Path
from simple_idml import idml


def validate_template_structure(idml_pkg):
    """
    Validate template has required XML tags and structure.

    Args:
        idml_pkg: IDMLPackage instance

    Returns:
        bool: True if validation passes

    Raises:
        ValueError: If template is missing required elements
    """
    required_tags = ['headline', 'subheadline', 'body', 'cta', 'main_image']
    xml_structure = idml_pkg.xml_structure

    print(f"\n🔍 Validating template structure...")

    for tag in required_tags:
        xpath = f"/Root/{tag}"
        elements = xml_structure.xpath(xpath)
        if not elements:
            raise ValueError(f"Template missing required tag: {tag}")
        print(f"   ✓ Found tag: {tag}")

    if not idml_pkg.spreads:
        raise ValueError("Template has no spreads")

    print(f"   ✓ Template has {len(idml_pkg.spreads)} spread(s)")
    print(f"   ✓ Template has {len(idml_pkg.stories)} story(ies)")
    print(f"✅ Template validation passed")

    return True


def modify_story_content(idml_pkg, tag_name, new_text):
    """
    Modify text content in existing story.

    Args:
        idml_pkg: IDMLPackage instance
        tag_name: XML tag name (e.g., 'headline')
        new_text: Text content to insert
    """
    xpath = f"/Root/{tag_name}"

    # Get the story for this element
    story = idml_pkg.get_story_object_by_xpath(xpath)
    element = idml_pkg.xml_structure.xpath(xpath)[0]
    element_id = element.get("Self")

    # Replace content
    story.set_element_content(element_id, new_text)

    # Synchronize writes the changes back to the XML file
    story.synchronize()

    print(f"   ✓ Updated '{tag_name}' with content ({len(new_text)} chars)")


def replace_image_in_frame(idml_pkg, tag_name, image_path):
    """
    Replace image in existing image frame by updating both BackingStory and Spread.

    Args:
        idml_pkg: IDMLPackage instance
        tag_name: XML tag name (e.g., 'main_image')
        image_path: Absolute path to image file
    """
    xpath = f"/Root/{tag_name}"

    # Verify image exists
    if not os.path.exists(image_path):
        print(f"   ⚠️  Warning: Image not found at {image_path}")
        return

    try:
        abs_image_path = os.path.abspath(image_path)

        # 1. Update XMLAttribute href in BackingStory DOM
        backing_dom = idml_pkg.backing_story.dom
        # Find XMLElement with matching MarkupTag
        xml_element = backing_dom.find(f".//XMLElement[@MarkupTag='XMLTag/{tag_name}']")

        if xml_element is not None:
            href_attr = xml_element.find("XMLAttribute[@Name='href']")

            if href_attr is not None:
                href_attr.set('Value', f'file://{abs_image_path}')
                idml_pkg.backing_story.synchronize()
            else:
                from lxml import etree
                href_attr = etree.SubElement(xml_element, 'XMLAttribute')
                href_attr.set('Name', 'href')
                href_attr.set('Self', f'{xml_element.get("Self")}XMLAttributenhref')
                href_attr.set('Value', f'file://{abs_image_path}')
                idml_pkg.backing_story.synchronize()

        # 2. Update Link element in Spread
        spread = idml_pkg.get_spread_object_by_xpath(xpath)
        spread_dom = spread.dom

        # Find all Link elements and update the one matching our image
        for link in spread_dom.findall(".//Link"):
            link_uri = link.get('LinkResourceURI', '')
            # Update any link pointing to an image file
            if 'placeholder.png' in link_uri or link_uri:
                link.set('LinkResourceURI', f'file:{abs_image_path}')

        spread.synchronize()

        print(f"   ✓ Updated '{tag_name}' with image: {os.path.basename(image_path)}")
    except Exception as e:
        print(f"   ⚠️  Could not update image for '{tag_name}': {e}")
        import traceback
        traceback.print_exc()


def generate_flyer_from_template(template_path, content, images, output_path):
    """
    Generate IDML from template with new content.

    Args:
        template_path: Path to minimal IDML template
        content: Dict of text content {tag: text}
        images: Dict of images {tag: path}
        output_path: Where to save generated IDML

    Returns:
        bool: True if successful
    """
    print(f"📂 Loading template: {template_path}")

    # Create temporary working directory
    temp_dir = tempfile.mkdtemp()

    try:
        # Copy template to output location
        print(f"📋 Copying template to output location...")
        shutil.copy(template_path, output_path)

        # Open the output file and extract to working copy
        idml_pkg = idml.IDMLPackage(output_path)

        # Extract to working directory (required for synchronize() to work)
        working_path = os.path.join(temp_dir, 'working')
        idml_pkg.extractall(working_path)
        idml_pkg.working_copy_path = working_path

        # Validate structure
        validate_template_structure(idml_pkg)

        print(f"\n📝 Modifying content...")

        # Update text content
        for tag, text in content.items():
            if tag in ['headline', 'subheadline', 'body', 'cta']:
                modify_story_content(idml_pkg, tag, text)

        # Update images
        for tag, img_path in images.items():
            if tag == 'main_image':
                replace_image_in_frame(idml_pkg, tag, img_path)

        # Close the ZIP file
        print(f"\n💾 Saving changes...")
        idml_pkg.close()

        # Recreate the IDML ZIP file from the modified working copy
        os.remove(output_path)
        with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_STORED) as new_zip:
            for root, dirs, files in os.walk(working_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, working_path)
                    new_zip.write(file_path, arcname)

        print(f"✅ Generation complete!")
        print(f"\n🎨 You can now open this file in Adobe InDesign:")
        print(f"   {output_path}")

        return True

    except ValueError as e:
        print(f"\n❌ Validation Error: {e}")
        print(f"\n💡 Make sure your template has all required XML tags:")
        print(f"   - headline, subheadline, body, cta, main_image")
        print(f"   - All tags should be under 'Root' element in XML Structure panel")
        return False

    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

    finally:
        # Cleanup temporary working directory
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)


def create_sample_content():
    """Create sample content for testing."""
    return {
        "headline": "Summer Sale Event!",
        "subheadline": "Up to 50% Off Everything",
        "body": "Visit our store this weekend for amazing deals on selected items. "
                "Limited time offer - don't miss out! Exclusive discounts on all "
                "categories including electronics, clothing, and home goods.",
        "cta": "Shop Now"
    }


def create_sample_images():
    """Create sample image mapping for testing."""
    project_root = Path(__file__).parent.parent
    return {
        # Use generated_image.png to demonstrate image replacement
        # (template uses placeholder.png, script replaces with generated_image.png)
        "main_image": str(project_root / "assets" / "generated_image.png"),
    }


def main():
    """Main entry point for the script."""
    print("=" * 60)
    print("🎨 IDML Flyer Generator - Minimal Template Approach")
    print("=" * 60)

    # Get project root directory
    project_root = Path(__file__).parent.parent

    # Define paths
    template_path = project_root / "templates" / "minimal_flyer_template.idml"
    output_path = project_root / "output" / "generated_flyer.idml"

    # Ensure output directory exists
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Check if template exists
    if not template_path.exists():
        print(f"\n❌ Template not found: {template_path}")
        print(f"\n📝 You need to create the minimal template first in InDesign.")
        print(f"\nInstructions:")
        print(f"1. Open InDesign, create new A4 document (1 page)")
        print(f"2. Add text frames and one image frame")
        print(f"3. Tag them in XML Structure panel with:")
        print(f"   - headline, subheadline, body, cta, main_image")
        print(f"4. Export as IDML to: {template_path}")
        print(f"\nSee the implementation plan for detailed steps.")
        return 1

    # Create sample content
    content = create_sample_content()
    images = create_sample_images()

    print(f"\n📋 Content to insert:")
    for key, value in content.items():
        display_value = f"{value[:50]}..." if len(value) > 50 else value
        print(f"   - {key}: {display_value}")

    print(f"\n🖼️  Images to insert:")
    for key, value in images.items():
        exists = "✓" if os.path.exists(value) else "✗"
        print(f"   - {key}: {os.path.basename(value)} [{exists}]")

    print(f"\n" + "=" * 60)

    # Generate the flyer
    success = generate_flyer_from_template(
        str(template_path),
        content,
        images,
        str(output_path)
    )

    print(f"\n" + "=" * 60)

    if success:
        print("🎉 Success! Open the generated IDML in InDesign to verify.")
        return 0
    else:
        print("❌ Generation failed. See error messages above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())

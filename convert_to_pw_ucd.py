#!/usr/bin/env python3
"""
Convert STL to UCD format matching Pointwise style output.
"""
import meshio
import numpy as np
import os
import glob
from datetime import datetime

def write_pointwise_ucd(mesh, filename):
    """Write UCD file in Pointwise format style."""
    
    # Get current date/time in Pointwise format
    now = datetime.now()
    date_str = now.strftime("%d-%b-%y   %H:%M:%S")
    
    with open(filename, 'w') as f:
        # Write header comments in Pointwise style
        f.write("#    UCD geometry file from Pointwise V18.4R4\n")
        f.write(f"#    {date_str}\n")
        f.write("#\n")
        
        # Write mesh dimensions: npoints ncells 0 0 0
        npoints = len(mesh.points)
        ncells = sum(len(cell.data) for cell in mesh.cells)
        f.write(f"{npoints} {ncells} 0 0 0\n")
        
        # Write points with scientific notation and proper spacing
        for i, point in enumerate(mesh.points, 1):
            x, y, z = point
            f.write(f"{i}    {x:.15e}   {y:.15e}   {z:.15e} \n")
        
        # Write cells
        cell_id = 1
        for cell_block in mesh.cells:
            cell_type = cell_block.type
            # Map meshio cell types to UCD format
            if cell_type == "triangle":
                ucd_type = "tri"
            elif cell_type == "quad":
                ucd_type = "quad"
            elif cell_type == "tetra":
                ucd_type = "tet"
            elif cell_type == "hexahedron":
                ucd_type = "hex"
            else:
                ucd_type = cell_type  # fallback
            
            for cell in cell_block.data:
                # UCD uses 1-based indexing
                vertices = [str(v + 1) for v in cell]
                # Format with proper spacing like Pointwise
                f.write(f"{cell_id} 0 {ucd_type}")
                for v in vertices:
                    f.write(f"         {v}")
                f.write("\n")
                cell_id += 1

def select_stl_file():
    """Find and let user select an STL file from input-files directory."""
    input_dir = "./input-files"
    
    # Find all STL files
    stl_pattern = os.path.join(input_dir, "*.stl")
    stl_files = glob.glob(stl_pattern)
    
    if not stl_files:
        print(f"No STL files found in {input_dir}")
        return None
    
    # Display available files
    print(f"\nFound {len(stl_files)} STL file(s) in {input_dir}:")
    print("-" * 50)
    
    for i, file_path in enumerate(stl_files, 1):
        file_name = os.path.basename(file_path)
        file_size = os.path.getsize(file_path)
        print(f"{i}. {file_name} ({file_size:,} bytes)")
    
    # Get user selection
    while True:
        try:
            choice = input(f"\nSelect file to convert (1-{len(stl_files)}) or 'q' to quit: ").strip()
            
            if choice.lower() == 'q':
                return None
            
            choice_num = int(choice)
            if 1 <= choice_num <= len(stl_files):
                selected_file = stl_files[choice_num - 1]
                print(f"Selected: {os.path.basename(selected_file)}")
                return selected_file
            else:
                print(f"Please enter a number between 1 and {len(stl_files)}")
                
        except ValueError:
            print("Please enter a valid number or 'q' to quit")
        except KeyboardInterrupt:
            print("\nOperation cancelled")
            return None

def main():
    print("STL to UCD Converter (Pointwise Format)")
    print("=" * 50)
    
    # Let user select STL file
    input_file = select_stl_file()
    if input_file is None:
        print("No file selected. Exiting.")
        return
    
    print(f"\nReading {input_file}...")
    try:
        mesh = meshio.read(input_file)
    except Exception as e:
        print(f"Error reading file: {e}")
        return
    
    # Create output directory if it doesn't exist
    output_dir = "./output-files"
    os.makedirs(output_dir, exist_ok=True)
    
    # Generate output filename in output-files directory
    base_name = os.path.basename(input_file).replace('.stl', '.ucd')
    output_file = os.path.join(output_dir, base_name)
    
    print(f"Writing {output_file} in Pointwise format...")
    try:
        write_pointwise_ucd(mesh, output_file)
        
        print(f"\n✓ Successfully created {output_file}")
        print(f"  Points: {len(mesh.points):,}")
        print(f"  Cells: {sum(len(cell.data) for cell in mesh.cells):,}")
        
        # Show output file info
        output_size = os.path.getsize(output_file)
        print(f"  Output size: {output_size:,} bytes")
        
    except Exception as e:
        print(f"Error writing file: {e}")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Convert ANSYS Fluent mesh (.msh) to Plot3D (.x) format
Since meshio doesn't support Plot3D directly, we'll create a custom converter
"""

import meshio
import numpy as np
import sys
import os

def get_coordinate_system_choice():
    """
    Let user choose coordinate system orientation
    """
    print("\nSelect coordinate system orientation:")
    print("=" * 50)
    print("1. Y-Normal, Z-Streamwise (X:i, Y:j, Z:k)")
    print("   - Normal flow in Y direction")
    print("   - Streamwise flow in Z direction")
    print("   - Current default mapping")
    print()
    print("2. Z-Normal, X-Streamwise (X:k, Y:i, Z:j)")  
    print("   - Normal flow in Z direction")
    print("   - Streamwise flow in X direction")
    print("   - Remapped coordinate system")
    print("=" * 50)
    
    while True:
        try:
            choice = input("Select coordinate system (1 or 2): ").strip()
            
            if choice == "1":
                return "y_normal"
            elif choice == "2": 
                return "z_normal"
            else:
                print("❌ Please enter 1 or 2")
        
        except KeyboardInterrupt:
            print("\n\n❌ Operation cancelled by user")
            return None

def write_plot3d_grid(filename, points, connectivity=None, coord_system="y_normal"):
    """
    Write grid points to Plot3D format (.x file)
    
    Args:
        filename (str): Output filename
        points (array): Array of grid points [N, 3]
        connectivity (optional): Cell connectivity information
        coord_system (str): "y_normal" or "z_normal"
    """
    
    # For Plot3D, we need structured grid data
    # Since we have unstructured data from Fluent, we'll write it as a single block
    
    # Determine grid dimensions (this is tricky for unstructured data)
    # We'll try to infer structure or write as a single line of points
    
    num_points = len(points)
    
    # Try to determine if we can infer a structured grid
    # For simplicity, we'll assume a 3D structured grid and try to find dimensions
    
    # Extract unique coordinates for each dimension
    x_coords = np.unique(np.round(points[:, 0], 6))
    y_coords = np.unique(np.round(points[:, 1], 6))
    z_coords = np.unique(np.round(points[:, 2], 6))
    
    if coord_system == "y_normal":
        # Y-Normal: X:i, Y:j, Z:k
        ni = len(x_coords)
        nj = len(y_coords)
        nk = len(z_coords)
        print(f"Y-Normal mapping: X→i({ni}), Y→j({nj}), Z→k({nk})")
    else:  # z_normal
        # Z-Normal: Y:i, Z:j, X:k  
        ni = len(y_coords)
        nj = len(z_coords)
        nk = len(x_coords)
        print(f"Z-Normal mapping: Y→i({ni}), Z→j({nj}), X→k({nk})")
    
    print(f"Detected grid dimensions: {ni} x {nj} x {nk}")
    print(f"Expected points: {ni * nj * nk}, Actual points: {num_points}")
    
    # Check if this is actually a structured grid
    if ni * nj * nk == num_points:
        print("Grid appears to be structured")
        structured = True
    else:
        print("Grid is unstructured - will write as single block")
        structured = False
        # For unstructured, we'll arrange as a single line
        ni = num_points
        nj = 1
        nk = 1
    
    with open(filename, 'w') as f:
        # Write Plot3D header (number of blocks)
        f.write("1\n")
        
        # Write grid dimensions for block 1
        f.write(f"{ni} {nj} {nk}\n")
        
        if structured:
            # Create structured grid by sorting points
            # Create a mapping of coordinates to indices
            if coord_system == "y_normal":
                # Y-Normal: X:i, Y:j, Z:k
                x_map = {coord: i for i, coord in enumerate(x_coords)}
                y_map = {coord: j for j, coord in enumerate(y_coords)}
                z_map = {coord: k for k, coord in enumerate(z_coords)}
                
                # Create structured array
                grid = np.zeros((ni, nj, nk, 3))
                
                for point in points:
                    i = x_map[round(point[0], 6)]
                    j = y_map[round(point[1], 6)]
                    k = z_map[round(point[2], 6)]
                    grid[i, j, k] = point
                
                # Write X coordinates
                for k in range(nk):
                    for j in range(nj):
                        for i in range(ni):
                            f.write(f"{grid[i, j, k, 0]:.6e}\n")
                
                # Write Y coordinates
                for k in range(nk):
                    for j in range(nj):
                        for i in range(ni):
                            f.write(f"{grid[i, j, k, 1]:.6e}\n")
                
                # Write Z coordinates
                for k in range(nk):
                    for j in range(nj):
                        for i in range(ni):
                            f.write(f"{grid[i, j, k, 2]:.6e}\n")
            
            else:  # z_normal
                # Z-Normal: Y:i, Z:j, X:k
                y_map = {coord: i for i, coord in enumerate(y_coords)}  # Y → i
                z_map = {coord: j for j, coord in enumerate(z_coords)}  # Z → j
                x_map = {coord: k for k, coord in enumerate(x_coords)}  # X → k
                
                # Create structured array with remapped dimensions
                grid = np.zeros((ni, nj, nk, 3))
                
                for point in points:
                    i = y_map[round(point[1], 6)]  # Y → i
                    j = z_map[round(point[2], 6)]  # Z → j
                    k = x_map[round(point[0], 6)]  # X → k
                    grid[i, j, k] = point
                
                # Write X coordinates (in IJK order)
                for k in range(nk):
                    for j in range(nj):
                        for i in range(ni):
                            f.write(f"{grid[i, j, k, 0]:.6e}\n")
                
                # Write Y coordinates (in IJK order)
                for k in range(nk):
                    for j in range(nj):
                        for i in range(ni):
                            f.write(f"{grid[i, j, k, 1]:.6e}\n")
                
                # Write Z coordinates (in IJK order)
                for k in range(nk):
                    for j in range(nj):
                        for i in range(ni):
                            f.write(f"{grid[i, j, k, 2]:.6e}\n")
        
        else:
            # Write as unstructured (single line)
            # X coordinates
            for point in points:
                f.write(f"{point[0]:.6e}\n")
            
            # Y coordinates
            for point in points:
                f.write(f"{point[1]:.6e}\n")
            
            # Z coordinates
            for point in points:
                f.write(f"{point[2]:.6e}\n")

def convert_fluent_to_plot3d(input_file, output_file, coord_system="y_normal"):
    """
    Convert ANSYS Fluent mesh file to Plot3D format
    """
    try:
        print(f"Reading mesh file: {input_file}")
        
        # Read the ANSYS Fluent mesh file
        mesh = meshio.read(input_file)
        
        # Print mesh information
        print(f"Mesh info:")
        print(f"  Number of points: {len(mesh.points)}")
        print(f"  Number of cells: {len(mesh.cells)}")
        print(f"  Cell types: {[cell.type for cell in mesh.cells]}")
        
        # Write to Plot3D format
        print(f"Writing to Plot3D format: {output_file}")
        write_plot3d_grid(output_file, mesh.points, coord_system=coord_system)
        
        print("Conversion completed successfully!")
        
        return True
        
    except Exception as e:
        print(f"Error during conversion: {str(e)}")
        print(f"Error type: {type(e).__name__}")
        import traceback
        traceback.print_exc()
        return False

def list_msh_files(directory="input-files"):
    """
    List all .msh files in the specified directory
    """
    if not os.path.exists(directory):
        return []
    
    msh_files = []
    for file in os.listdir(directory):
        if file.lower().endswith('.msh'):
            msh_files.append(file)
    
    return sorted(msh_files)

def get_user_choice(msh_files):
    """
    Let user choose which .msh file to convert
    """
    if not msh_files:
        print("No .msh files found in input-files directory!")
        return None
    
    print("\nAvailable .msh files in input-files directory:")
    print("=" * 60)
    for i, file in enumerate(msh_files, 1):
        file_path = os.path.join("input-files", file)
        if os.path.exists(file_path):
            size = os.path.getsize(file_path)
            size_mb = size / (1024 * 1024)
            if size_mb >= 1:
                size_str = f"{size_mb:.1f} MB"
            else:
                size_str = f"{size:,} bytes"
            print(f"{i:2d}. {file:<30} ({size_str})")
        else:
            print(f"{i:2d}. {file:<30} (file not found)")
    
    print("=" * 60)
    print("Enter 'q' to quit")
    
    while True:
        try:
            choice = input(f"\nSelect file to convert (1-{len(msh_files)}): ").strip()
            
            if choice.lower() == 'q':
                return None
            
            choice_num = int(choice)
            if 1 <= choice_num <= len(msh_files):
                return msh_files[choice_num - 1]
            else:
                print(f"❌ Please enter a number between 1 and {len(msh_files)}")
        
        except ValueError:
            print("❌ Please enter a valid number or 'q' to quit")
        except KeyboardInterrupt:
            print("\n\n❌ Operation cancelled by user")
            return None

def main():
    print("🔄 ANSYS Fluent (.msh) to Plot3D (.x) Converter")
    print("=" * 50)
    
    # Find all .msh files in input-files directory
    msh_files = list_msh_files("input-files")
    
    # Let user choose which file to convert
    selected_file = get_user_choice(msh_files)
    
    if selected_file is None:
        print("\n❌ No file selected. Exiting.")
        return 0
    
    # Let user choose coordinate system
    coord_system = get_coordinate_system_choice()
    
    if coord_system is None:
        print("\n❌ No coordinate system selected. Exiting.")
        return 0
    
    # Define input and output files
    input_file = os.path.join("input-files", selected_file)
    
    # Add coordinate system suffix to output filename
    base_name = os.path.splitext(selected_file)[0]
    if coord_system == "y_normal":
        suffix = "_y-normal"
    else:
        suffix = "_z-normal"
    output_filename = base_name + suffix + ".x"
    output_file = os.path.join("output-files", output_filename)
    
    print(f"\n✅ Selected file: {selected_file}")
    print(f"🧭 Coordinate system: {coord_system.replace('_', '-').title()}")
    print(f"📁 Output will be saved as: {output_file}")
    print("=" * 50)
    
    # Create output directory if it doesn't exist
    os.makedirs("output-files", exist_ok=True)
    
    # Perform conversion
    success = convert_fluent_to_plot3d(input_file, output_file, coord_system)
    
    if success:
        print(f"\n🎉 Conversion successful!")
        print(f"📂 Input:  {input_file}")
        print(f"📄 Output: {output_file}")
        
        # Show file size
        if os.path.exists(output_file):
            size = os.path.getsize(output_file)
            size_mb = size / (1024 * 1024)
            if size_mb >= 1:
                size_str = f"{size_mb:.1f} MB"
            else:
                size_str = f"{size:,} bytes"
            print(f"💾 Output file size: {size_str}")
        
        return 0
    else:
        print("\n❌ Conversion failed!")
        return 1

if __name__ == "__main__":
    sys.exit(main())

# Mesh Conversion Toolkit

This repository is for converting grids from ANSYS Meshing to be readable by [VFS-Geophysics](https://mhkdr.openei.org/submissions/496) Immersed Boundary Method (IBM). The structured fluid domain mesh from ANSYS is MSH (*.msh) format which will be converted to PLOT3D (*.x) for Pointwise. The unstructured triangular IB domain mesh is STL file from ANSYS which will be converted to UCD for Pointwise.

### 📦 **Package Contents**

```
meshio-toolkit/
├── 📁 input-files/           # Source mesh files
│   ├── test-channel.msh      # ANSYS Fluent mesh (2.7MB)
│   └── test-cyl.stl          # STL surface mesh (29KB)
├── 📁 output-files/          # Converted results  
│   ├── test-channel.x        # PLOT3D format (1.7MB)
│   └── test-cyl.ucd          # UCD format (50KB)
├── 🔧 convert_to_pw_ucd.py   # STL → UCD converter
├── 🔧 convert_to_plot3d_custom.py  # MSH → PLOT3D converter
├── 📋 requirements.txt       # Python dependencies
├── 🐍 environment.yml        # Conda environment
└── 📖 README.md             # This documentation
```

## Features

### 🔄 **Format Converters**
- **STL to UCD**: Convert unstructured triangular IB domain mesh (STL) from ANSYS to UCD format for Pointwise
- **MSH to PLOT3D**: Convert structured fluid domain mesh (MSH) from ANSYS Meshing to PLOT3D format for Pointwise with proper coordinate system alignment for VFS-Geophysics IBM method

### 📁 **Organized Workflow**
- **Input files**: Place source files in `input-files/` directory
- **Output files**: Converted files automatically saved to `output-files/` directory
- **Interactive selection**: Menu-driven file selection for easy use

### 🎯 **Supported Formats**
- **Input**: STL (unstructured triangular IB domain), MSH (structured fluid domain from ANSYS Meshing)
- **Output**: UCD (Pointwise), PLOT3D (.x for Pointwise)

### ✅ **Core Features Status**
- **STL to UCD Conversion** ✓ Working (Unstructured triangular IB domain)
- **MSH to PLOT3D Conversion** ✓ Working (Structured fluid domain for VFS-Geophysics)
- **Interactive File Selection** ✓ Working
- **Automatic Directory Management** ✓ Working
- **Structured Grid Detection** ✓ Working
- **Boundary Condition Parsing** ✓ Working

## Installation

### 🚀 **Quick Setup (Recommended)**

```bash
# Option 1: Conda (Recommended)
conda env create -f environment.yml
conda activate meshio-toolkit

# Option 2: pip
pip install -r requirements.txt

# Then start converting
python convert_to_pw_ucd.py              # STL → UCD (IB domain for VFS-Geophysics)
python convert_to_plot3d_custom.py       # MSH → PLOT3D (Fluid domain for VFS-Geophysics)
```

### Option 1: Using Conda (Recommended)

```bash
# Create environment from file
conda env create -f environment.yml

# Activate environment
conda activate meshio-toolkit
```

### Option 2: Using pip

```bash
# Create virtual environment
python -m venv meshio-env

# Activate environment (Windows)
meshio-env\\Scripts\\activate

# Activate environment (Linux/Mac)
source meshio-env/bin/activate

# Install requirements
pip install -r requirements.txt
```

### Option 3: Manual Installation

```bash
pip install meshio>=5.3.0 numpy>=1.21.0 scipy>=1.7.0 matplotlib>=3.5.0
```

## Quick Start

### 1. **Setup Directory Structure**
```
meshio-toolkit/
├── input-files/     # Place your source mesh files here
├── output-files/    # Converted files will be saved here
├── convert_to_pw_ucd.py
├── convert_to_plot3d_custom.py
└── other scripts...
```

### 2. **Convert STL to UCD Format**
```bash
python convert_to_pw_ucd.py
```
- Automatically finds STL files in `input-files/`
- Interactive menu to select file
- Outputs Pointwise-compatible UCD format for unstructured triangular IB domain

### 3. **Convert MSH to PLOT3D Format**
```bash
python convert_to_plot3d_custom.py
```
- Finds ANSYS Meshing .msh files
- Automatically detects structured grid dimensions
- Outputs PLOT3D ASCII format for structured fluid domain

## Scripts Overview

### Core Conversion Scripts

| Script | Input | Output | Description |
|--------|-------|--------|-------------|
| `convert_to_pw_ucd.py` | STL | UCD | Unstructured triangular IB domain mesh for VFS-Geophysics |
| `convert_to_plot3d_custom.py` | MSH | PLOT3D | Structured fluid domain mesh for VFS-Geophysics IBM method |

## Usage Examples

### Example 1: STL to UCD Conversion
```bash
$ python convert_to_pw_ucd.py

STL to UCD Converter (Pointwise Format)
==================================================

Found 2 STL file(s) in ./input-files:
--------------------------------------------------
1. test-cyl.stl (29,284 bytes)
2. wing-surface.stl (156,890 bytes)

Select file to convert (1-2) or 'q' to quit: 1
Selected: test-cyl.stl

✓ Successfully created ./output-files/test-cyl.ucd
  Points: 294
  Cells: 584
  Output size: 49,940 bytes
```

### Example 2: MSH to PLOT3D Conversion
```bash
$ python convert_to_plot3d_custom.py

ANSYS Fluent .msh to PLOT3D Converter
==================================================
✓ Automatically detects structured grid dimensions
✓ Extracts and displays boundary condition information
✓ Orients grid for Pointwise coordinate system:
  • i-direction = +X axis
  • j-direction = +Y axis
  • k-direction = +Z axis
  • Boundaries: k-min=inlet, k-max=outlet, i/j=walls

Found 1 MSH file(s) in ./input-files:
--------------------------------------------------
1. test-channel.msh (1,012,914 bytes)

Select file to convert (1-1) or 'q' to quit: 1
Selected: test-channel.msh

## File Format Details

### UCD Format (AVS/Pointwise)
- **Use case**: Unstructured triangular IB domain data for VFS-Geophysics IBM method, compatible with Pointwise
- **Features**: Scientific notation, 1-based indexing, proper headers
- **Applications**: VFS-Geophysics preprocessing, IBM domain definition

### PLOT3D Format
- **Use case**: Structured fluid domain grids for VFS-Geophysics IBM method
- **Features**: ASCII format, Fortran ordering, block structure
- **Applications**: VFS-Geophysics structured fluid domain, IBM method solvers

### Supported Input Formats
- **STL**: Unstructured triangular surface meshes from ANSYS (IB domain)
- **MSH**: ANSYS Meshing structured format (fluid domain)

## Troubleshooting

### Common Issues

1. **"File not found" errors**
   - Ensure files are in `input-files/` directory
   - Check file extensions (.stl, .msh, etc.)

2. **Import errors**
   - Verify all dependencies are installed: `pip list`
   - Activate the correct environment

3. **Mesh structure warnings**
   - Some meshes may not be perfectly structured
   - Scripts will create approximations when needed

4. **Large file processing**
   - For very large meshes, consider using smaller test files first
   - Monitor memory usage during conversion

### Getting Help

1. **Check error messages** - scripts provide detailed error information
2. **Verify input files** - ensure files are valid mesh formats
3. **Test with sample files** - use provided test files to verify setup

## Development

### Adding New Formats

To add support for new mesh formats:

1. Check [meshio documentation](https://github.com/nschloe/meshio) for supported formats
2. Modify the file selection functions to include new extensions
3. Add format-specific conversion logic if needed

### Testing

```bash
# Run with test files
python convert_to_pw_ucd.py          # Test with test-cyl.stl
python convert_to_plot3d_custom.py   # Test with test-channel.msh
```

## Requirements

### 📋 **Dependencies (requirements.txt)**

**Required:**
- meshio>=5.3.0 (mesh I/O)
- numpy>=1.21.0 (numerical computing)
- scipy>=1.7.0 (scientific computing)

**Optional:**
- matplotlib>=3.5.0 (plotting)
- vtk>=9.0.0 (extended formats)

### 🐍 **Conda Environment (environment.yml)**

**Channels:**
- conda-forge, defaults

**Core Dependencies:**
- python>=3.8, numpy, scipy, matplotlib
- pip: meshio, vtk

## 🎉 **Production Ready Status**

**Environment:** ✅ Clean and essential  
**Dependencies:** ✅ Minimal required packages  
**Converters:** ✅ Two core conversion tools  
**Setup:** ✅ One command installation  
**Usage:** ✅ Interactive menu systems  
**Status:** ✅ Production Ready

### 🔄 **Available Conversions**

| From | To | Script | Status |
|------|----|---------| -------|
| STL (IB domain) | UCD | `convert_to_pw_ucd.py` | ✅ Ready |
| MSH (Fluid domain) | PLOT3D | `convert_to_plot3d_custom.py` | ✅ Ready |

### 💡 **Key Benefits**

- **No bloat** - Only essential files included
- **Interactive menus** - User-friendly file selection
- **Smart detection** - Automatic grid structure analysis  
- **Professional formats** - Pointwise & NASA compatible
- **Clean workflow** - Organized input/output separation
- **Boundary condition parsing** - Extracts and displays BC information from ANSYS meshes (shown during conversion)

## License

This toolkit is provided as-is for educational and research purposes.


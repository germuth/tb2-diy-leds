#!/usr/bin/env python3
"""Generates 3D-printable STL files for Tension Board 2 (TB2) Light Caps & Extension Pipes."""
import math
import os
import struct


def revolve_profile(profile_rz, n_seg=72, offset_x=0.0, offset_y=0.0):
  tris = []
  angles = [2.0 * math.pi * i / n_seg for i in range(n_seg)]
  for i in range(n_seg):
    a0 = angles[i]
    a1 = angles[(i + 1) % n_seg]
    c0, s0 = math.cos(a0), math.sin(a0)
    c1, s1 = math.cos(a1), math.sin(a1)
    for j in range(len(profile_rz) - 1):
      r0, z0 = profile_rz[j]
      r1, z1 = profile_rz[j + 1]
      p00 = (offset_x + r0 * c0, offset_y + r0 * s0, z0)
      p01 = (offset_x + r0 * c1, offset_y + r0 * s1, z0)
      p10 = (offset_x + r1 * c0, offset_y + r1 * s0, z1)
      p11 = (offset_x + r1 * c1, offset_y + r1 * s1, z1)
      if r0 == 0.0 and r1 > 0.0:
        tris.append((p00, p10, p11))
      elif r1 == 0.0 and r0 > 0.0:
        tris.append((p00, p10, p01))
      elif r0 > 0.0 and r1 > 0.0:
        tris.append((p00, p10, p11))
        tris.append((p00, p11, p01))
  return tris


def make_cap_profile(outer_d=10.35, height=10.0, wall=1.2, roof=1.6, chamfer=0.5):
  """Prints lens-face down on the build plate (z=0 is front face, z=height is rear skirt with lead-in chamfer)."""
  r_out = outer_d / 2.0
  r_in = r_out - wall
  return [
      (0.0, 0.0),
      (r_out - 0.25, 0.0),
      (r_out, 0.25),
      (r_out, height - chamfer),
      (r_out - chamfer, height),
      (r_in, height),
      (r_in, roof),
      (0.0, roof),
  ]


def make_pipe_profile(outer_d=10.20, inner_d=6.60, height=38.1, chamfer=0.4):
  r_out = outer_d / 2.0
  r_in = inner_d / 2.0
  return [
      (r_in, 0.0),
      (r_out - chamfer, 0.0),
      (r_out, chamfer),
      (r_out, height - chamfer),
      (r_out - chamfer, height),
      (r_in, height),
      (r_in, 0.0),
  ]


def write_binary_stl(path, tris, header_text="TB2 Light Cap"):
  header = header_text.encode("ascii")[:80].ljust(80, b" ")
  with open(path, "wb") as f:
    f.write(header)
    f.write(struct.pack("<I", len(tris)))
    for p1, p2, p3 in tris:
      ux, uy, uz = p2[0] - p1[0], p2[1] - p1[1], p2[2] - p1[2]
      vx, vy, vz = p3[0] - p1[0], p3[1] - p1[1], p3[2] - p1[2]
      nx = uy * vz - uz * vy
      ny = uz * vx - ux * vz
      nz = ux * vy - uy * vx
      length = math.sqrt(nx * nx + ny * ny + nz * nz) or 1.0
      nx, ny, nz = nx / length, ny / length, nz / length
      f.write(struct.pack("<12fH", nx, ny, nz, *p1, *p2, *p3, 0))


if __name__ == "__main__":
  out_dir = os.path.dirname(os.path.abspath(__file__))
  write_binary_stl(
      os.path.join(out_dir, "tb2_light_cap_small_5mm.stl"),
      revolve_profile(make_cap_profile(outer_d=10.35, height=5.0)),
      "TB2 Small Light Cap 5mm x 10.35mm",
  )
  write_binary_stl(
      os.path.join(out_dir, "tb2_light_cap_large_10mm.stl"),
      revolve_profile(make_cap_profile(outer_d=10.35, height=10.0)),
      "TB2 Large Light Cap 10mm x 10.35mm",
  )
  write_binary_stl(
      os.path.join(out_dir, "tb2_light_extension_pipe_38mm.stl"),
      revolve_profile(make_pipe_profile(outer_d=10.20, inner_d=6.60, height=38.1)),
      "TB2 Light Extension Pipe 38.1mm",
  )
  test_tris = []
  for idx, od in enumerate([10.1, 10.2, 10.3, 10.4, 10.5]):
    h = 6.0 + idx * 1.0
    test_tris.extend(
        revolve_profile(make_cap_profile(outer_d=od, height=h), offset_x=idx * 15.0)
    )
  write_binary_stl(
      os.path.join(out_dir, "tb2_light_cap_fit_test_10.1_to_10.5mm.stl"),
      test_tris,
      "TB2 Fit Test 10.1-10.5mm (heights 6-10mm)",
  )

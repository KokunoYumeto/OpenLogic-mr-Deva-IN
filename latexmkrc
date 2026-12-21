# Engine for मराठी; give the engine explicitly in content subdirectories.
$pdf_mode = 5;

# Keep source filenames; identify this language on every output.
$jobname = '%A-mr';

add_cus_dep('glo','gls',0,'olp_glossary');
sub olp_glossary {
  return system('makeglossaries', $_[0]);
}

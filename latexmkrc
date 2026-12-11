# Engine for मराठी; give the engine explicitly in content subdirectories.
$pdf_mode = 5;

# BEGIN OLP COVERAGE PREFLIGHT
# A clone needs Python 3.11+ and the unchanged upstream beside locale/<langid>.
if (-e 'tools/update_coverage.py' && -e '../../sty/open-logic.sty') {
  my $olp_coverage_python = $ENV{'PYTHON'} || 'python3';
  system($olp_coverage_python, 'tools/update_coverage.py', '--upstream', '../..') == 0
    or die "Open Logic coverage preflight failed; no build was started.\n";
}
# END OLP COVERAGE PREFLIGHT

# Keep source filenames; identify this language on every output.
$jobname = '%A-mr';

# संपूर्ण मजकूर, पाठ्यपुस्तके आणि उतारे यांसाठी latexmk ची मांडणी
$pdf_mode = 5;

# PDF च्या नावात भाषा जोडा: open-logic-complete-mr.pdf
$jobname = '%A-mr';

# पाठ्यपुस्तकांतील संज्ञासूची
# Glossary: makeindex reads a copy of the .glo with the page numbers plain (right-to-left books write
# them as \babelsublr{N}); the group headings it writes get plain labels g1, g2, ..., because for a key
# outside ASCII it writes the first byte of the first letter (the index style does not print them)
add_cus_dep('glo','gls',0,'olgloss');
sub olgloss {
  my ($base)=@_;
  open(my $in,'<:raw',"$base.glo") or return 1;
  my $t=do { local $/; <$in> }; close $in;
  $t =~ s/\\babelsublr\s*\{([0-9ivxlcdm]+)\}/$1/gi;
  open(my $out,'>:raw',"$base-plain.glo") or return 1; print $out $t; close $out;
  my $r=system('makeindex','-s',"$base.ist",'-t',"$base.glg",'-o',"$base.gls","$base-plain.glo");
  if (open(my $g,'<:raw',"$base.gls")) {
    my $s=do { local $/; <$g> }; close $g; my $n=0;
    $s =~ s/\\glsgroupheading\{[^}]*\}/'\\glsgroupheading{g'.(++$n).'}'/ge;
    open(my $o,'>:raw',"$base.gls") or return 1; print $o $s; close $o;
  }
  return $r;
}

# With biblatex, a text needs a few more passes than the default of 5
$max_repeat = 8;

# biber must not cut a letter of a non-Latin script in two
$biber = 'biber --output-safechars --output-encoding=UTF-8 %O %S';

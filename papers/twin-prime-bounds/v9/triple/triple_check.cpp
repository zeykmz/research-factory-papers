// Independent sum of the ordered three-prime cells. No LP or sieve-table code.
// g++ -O3 -std=c++17 triple_check.cpp -lgmpxx -lgmp -o triple_check
// ./triple_check /path/to/triple [optional-coefficients-file]
#include <algorithm>
#include <array>
#include <fstream>
#include <gmpxx.h>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
using index3 = std::array<int,3>;
using rows = std::map<index3, std::pair<unsigned long,mpz_class>>;
static_assert(sizeof(unsigned long) >= 8);
static void require(bool test) {
    if (!test) throw std::runtime_error("triple certificate mismatch");
}
static rows independent(int mesh) {
    rows result;
    const int width = mesh/200;
    const mpz_class numerator0 = mpz_class("8000000000000000000") * mesh;
    mpz_class term;
    // Reversed scan from the largest UPPER face. Include even bins with no award.
    for (int x=28*width;x>24*width;--x)
    for (int y=x;y>24*width;--y)
    for (int z=y;z>24*width;--z) {
        const int total=x+y+z;
        // Tests after eliminating a chosen pair. The argument is the unused prime.
        const int first=104*width-2-total, second=304*width-5*total;
        int residual=0;
        for (int omitted: {x,y,z})
            residual=std::max(residual,std::min(first-omitted, second+3*omitted));
        if (residual == 0) continue;
        // Exact sequential divisions of nonnegative rational numbers.
        const unsigned long d = 96*width + residual;
        const unsigned long sym = (1+(x==y))*(1+(y==z)+(x==z));
        const unsigned long volume = sym*x*y*z;
        mpz_mul_ui(term.get_mpz_t(),numerator0.get_mpz_t(),residual);
        mpz_fdiv_q_ui(term.get_mpz_t(),term.get_mpz_t(),volume);
        mpz_fdiv_q_ui(term.get_mpz_t(),term.get_mpz_t(),d*d);
        if (!mpz_sgn(term.get_mpz_t())) continue;
        const auto block=[&](int t){return (t-1)/width-24;};
        auto &out=result[{block(x),block(y),block(z)}];
        ++out.first;
        out.second+=term;
    }
    return result;
}
int main(int argc,char**argv) {
    require(argc==2 || argc==3);
    std::string dir=argv[1];
    std::map<index3,mpz_class> weights;
    std::ifstream in(argc==3? std::string(argv[2]):dir+"/coefficients.txt");
    index3 i;
    mpz_class q;
    while (in>>i[0]>>i[1]>>i[2]>>q)
        require(q>=0 && weights.emplace(i,q).second);
    require(in.eof() && !weights.empty());
    for (const int mesh: {2000,20000,60000}) {
        const auto sums=independent(mesh);
        std::ifstream reference(dir+"/t"+std::to_string(mesh)+".txt");
        rows witness;
        unsigned long count;
        while (reference>>i[0]>>i[1]>>i[2]>>count>>q)
            require(witness.emplace(i,std::make_pair(count,q)).second);
        require(reference.eof() && witness==sums);
        mpz_class total=0, positive=0, raw=0;
        for (auto const& x:sums) {
            positive+=x.second.first;
            raw+=x.second.second;
        }
        for (auto const& a:weights) total+=a.second*sums.at(a.first).second;
        std::cout<<mesh<<" matched "<<sums.size()<<" bins, "<<positive
                 <<" positive cells, sum "<<raw<<", weighted floor "<<total/100000<<std::endl;
    }
}

// Independent coefficient certificate for zero forcing on short caterpillar spines.
// Build with g++ -O3 -std=c++17 audit_mixed_forts.cpp -o audit_mixed_forts
// Run audit_mixed_forts 12. No auxiliary data, packages or project code are used.
//
// The transfer is generated from possible forts. The comparison uses direct
// ternary monomial convolution and explicitly accounts for the variable order.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using Count = std::int64_t;
using Integer = __int128;
constexpr int maximum_length = 14;
constexpr int width = 2 * maximum_length + 1;
using Degrees = std::array<Count, width>;
using BigDegrees = std::array<Integer, width>;

// A possible fort is represented by bits (p,q,t), where p is its most recent
// spine choice, q is the next proposed choice, and t remembers a previous 1.
// A set of possible triples is a mask on 8 bits.
int bit(int p, int q, int t) { return 1 << (4*p + 2*q + t); }

int advance(int mask, int letter) {
    int e = letter & 1;        // entire current cluster is initially white
    int d = letter >> 1;       // one initially white leaf at this cluster
    int next = 0;
    for (int p = 0; p < 2; ++p)
        for (int q = 0; q < 2; ++q)
            for (int t = 0; t < 2; ++t)
                if ((mask & bit(p,q,t)) && q <= e)
                    for (int r = 0; r < 2; ++r)
                        if (q || d || p == r) next |= bit(q,r,t || q);
    // A nonempty fort with trailing 00 extends through every remaining letter.
    return (next & bit(0,0,1)) ? -1 : next;
}

struct Automaton {
    std::vector<int> masks;
    std::vector<std::array<int,4>> transitions;
    std::vector<bool> accepts;
    Automaton() {
        masks.push_back(bit(0,0,0) | bit(0,1,0));
        std::map<int,int> index{{masks.front(), 0}};
        for (unsigned i = 0; i != masks.size(); ++i) {
            std::array<int,4> row;
            for (int letter = 0; letter != 4; ++letter) {
                int next = advance(masks[i], letter);
                if (next < 0) {
                    row[letter] = -1;
                    continue;
                }
                auto inserted = index.emplace(next, int(masks.size()));
                if (inserted.second) masks.push_back(next);
                row[letter] = inserted.first->second;
            }
            transitions.push_back(row);
            // The next, virtual spine position to the right is 0.
            accepts.push_back(!(masks[i] & (bit(0,0,1) | bit(1,0,1))));
        }
    }
};

struct Prefix {
    int variables;
    int degree;
    int states;
    // Index (distinguished-white-leaf subset, possible-fort state).
    std::vector<Degrees> counts;
    Prefix(int h, int d, int s): variables(h), degree(d), states(s),
                                  counts((1 << h)*s) {}
};

Prefix append(const Prefix& prefix, char site, const Automaton& automaton) {
    bool heavy = site == 'H';
    int leaves = heavy ? 2 : site - '0';
    int subsets = 1 << prefix.variables;
    Prefix next(prefix.variables + heavy, prefix.degree + 1 + (leaves > 0),
                prefix.states);
    for (int white_leaf = 0; white_leaf <= std::min(1,leaves); ++white_leaf) {
        for (int white_spine = 0; white_spine <= 1; ++white_spine) {
            int all_white = white_spine && white_leaf == leaves;
            int letter = all_white + 2*white_leaf;
            int shift = white_leaf + white_spine;
            // At a heavy site an ordinary white leaf has two choices.
            // In the separate coefficient containing its variable there is
            // exactly one distinguished white leaf, with multiplicity one.
            int multiplicity = white_leaf ? leaves : 1;
            for (int s = 0; s != prefix.states; ++s) {
                int destination = automaton.transitions[s][letter];
                if (destination < 0) continue;
                for (int mask = 0; mask != subsets; ++mask) {
                    const auto& source = prefix.counts[mask*prefix.states+s];
                    auto& target = next.counts[mask*prefix.states+destination];
                    for (int k = 0; k <= prefix.degree; ++k)
                        target[k+shift] += multiplicity*source[k];
                    if (heavy && white_leaf) {
                        auto& marked = next.counts[(mask+subsets)*prefix.states+destination];
                        for (int k = 0; k <= prefix.degree; ++k)
                            marked[k+shift] += source[k];
                    }
                }
            }
        }
    }
    return next;
}

std::vector<Degrees> accepted(const Prefix& prefix, const Automaton& automaton) {
    std::vector<Degrees> result(1 << prefix.variables);
    for (unsigned mask = 0; mask < result.size(); ++mask)
        for (int s = 0; s != prefix.states; ++s)
            if (automaton.accepts[s])
                for (int k = 0; k <= prefix.degree; ++k)
                    result[mask][k] += prefix.counts[mask*prefix.states+s][k];
    return result;
}

struct Exponents {
    std::vector<std::vector<std::pair<int,int>>> products;
    std::vector<std::vector<int>> predecessors;
    std::vector<int> twos;
    explicit Exponents(int h) {
        std::vector<int> pow3(h+1, 1);
        for (int i = 1; i <= h; ++i) pow3[i] = 3*pow3[i-1];
        int terms = pow3[h];
        products.resize(terms);
        predecessors.resize(terms);
        twos.resize(terms, 0);
        for (int exponent = 0; exponent != terms; ++exponent)
            for (int i = 0; i != h; ++i) {
                int digit = (exponent / pow3[i]) % 3;
                if (digit) predecessors[exponent].push_back(exponent-pow3[i]);
                if (digit == 2) ++twos[exponent];
            }
        std::vector<int> enc(1 << h);
        for (int a = 0; a < 1 << h; ++a)
            for (int i = 0; i != h; ++i)
                if (a & (1 << i)) enc[a] += pow3[i];
        for (int a = 0; a < 1 << h; ++a)
            for (int b = a; b < 1 << h; ++b)
                products[enc[a]+enc[b]].emplace_back(a,b);
    }
};

struct Totals {
    std::uint64_t words = 0;
    std::uint64_t tested = 0;
    std::uint64_t positive = 0;
};

void check_integer(Integer coefficient, int multiplicity, Totals& totals,
                   const std::string& word, int k, int exponent, bool cubic) {
    if (coefficient < 0)
        throw std::runtime_error("negative coefficient, word="+word+" k="+
                std::to_string(k)+" ternary index="+std::to_string(exponent)
                +(cubic ? " in the order slope" : " in the full gap"));
    totals.tested += multiplicity;
    if (coefficient > 0) totals.positive += multiplicity;
}

void verify_word(const std::string& word, const Prefix& prefix,
                 const Automaton& automaton, const Exponents& exponents,
                 Totals& totals) {
    ++totals.words;
    const auto c = accepted(prefix, automaton);
    int d = prefix.degree;
    int n0 = d + prefix.variables; // actual order n=n0+sum of the variables
    int terms = int(exponents.products.size());
    std::vector<BigDegrees> gap(terms), slope(terms);
    for (int term = 0; term < terms; ++term) {
        BigDegrees square{}, cross{};
        for (auto [a,b] : exponents.products[term]) {
            const auto& left=c[a];
            const auto& right=c[b];
            if (a == b) {
                for (int k = 1; k < d; ++k) {
                    square[k] += Integer(left[k])*left[k];
                    cross[k] += Integer(left[k-1])*left[k+1];
                }
            } else {
                for (int k = 1; k < d; ++k) {
                    square[k] += 2*Integer(left[k])*right[k];
                    cross[k] += Integer(left[k-1])*right[k+1]+
                                Integer(right[k-1])*left[k+1];
                }
            }
        }
        for (int k = 1; k < d; ++k) {
            slope[term][k] = k*square[k] - (k+1)*cross[k];
            gap[term][k] = (n0-k)*slope[term][k] - (k+1)*cross[k];
        }
    }
    for (int term = 0; term < terms; ++term) {
        for (int previous : exponents.predecessors[term])
            for (int k = 1; k < d; ++k) gap[term][k] += slope[previous][k];
        for (int k = 1; k < d; ++k) {
            check_integer(gap[term][k], 1, totals, word, k, term, false);
            // Each position carrying an exponent 2 here gives one distinct
            // monomial with a 3 when it is incremented. Only this slope
            // contributes, and two positions cannot both have exponent 3.
            if (exponents.twos[term])
                check_integer(slope[term][k], exponents.twos[term], totals,
                              word, k, term, true);
        }
    }
}

std::vector<Count> literal_white_counts(const std::vector<int>& leaves) {
    int m = int(leaves.size());
    int n = m;
    for (int a : leaves) n += a;
    std::vector<unsigned> edge(n);
    auto link = [&](int u, int v) { edge[u] |= 1u<<v; edge[v] |= 1u<<u; };
    for (int i = 1; i < m; ++i) link(i-1,i);
    int leaf = m;
    for (int i = 0; i < m; ++i)
        for (int j = 0; j < leaves[i]; ++j) link(i,leaf++);
    std::vector<Count> result(n+1);
    unsigned full=(1u<<n)-1;
    for (unsigned initial=0; initial <=full; ++initial) {
        unsigned white = initial;
        while (white) {
            unsigned changed = 0;
            for (unsigned blue=full^white; blue; blue &= blue-1) {
                unsigned occupied = edge[__builtin_ctz(blue)] & white;
                if (occupied && !(occupied & (occupied-1))) changed |= occupied;
            }
            if (!changed) break;
            white ^= changed;
        }
        if (!white) ++result[__builtin_popcount(initial)];
    }
    return result;
}

void literal_suite(const Prefix& prefix, const Automaton& automaton,
                   std::vector<int>& leaves, int active_variables,
                   int& models, Count& subsets) {
    if (!leaves.empty()) {
        auto c=accepted(prefix, automaton);
        auto expected=literal_white_counts(leaves);
        for (int k=0; k<int(expected.size()); ++k) {
            Count sum=0;
            for (int mask=0; mask<int(c.size()); ++mask)
                if (!(mask & ~active_variables) && k <= prefix.degree) sum+=c[mask][k];
            if (sum!=expected[k]) throw std::runtime_error("literal forcing discrepancy");
        }
        ++models;
        subsets += Count(1) << (expected.size()-1);
    }
    if (leaves.size() == 4) return;
    for (int a=0; a<=3; ++a) {
        leaves.push_back(a);
        auto next=append(prefix, a<2 ? char('0'+a) : 'H', automaton);
        int variables=active_variables | ((a==3) << prefix.variables);
        literal_suite(next,automaton,leaves,variables,models,subsets);
        leaves.pop_back();
    }
}

void enumerate(int limit, std::string& word, const Prefix& prefix,
               const Automaton& automaton, const std::vector<Exponents>& exponents,
               std::vector<Totals>& totals) {
    if (!word.empty() && !std::lexicographical_compare(word.rbegin(),word.rend(),
                                                        word.begin(),word.end()))
        verify_word(word,prefix,automaton,exponents[prefix.variables],totals[word.size()]);
    if (int(word.size()) == limit) return;
    for (char site : std::string("01H")) {
        if (site=='H' && !word.empty() && word.back()=='H') continue;
        word.push_back(site);
        auto next=append(prefix,site,automaton);
        enumerate(limit,word,next,automaton,exponents,totals);
        word.pop_back();
    }
}

int main(int argc, char** argv) {
    int limit = argc > 1 ? std::stoi(argv[1]) : 11;
    if (limit < 1 || limit > maximum_length)
        throw std::runtime_error("length must be between 1 and 14");
    // At all variables 1, a site has at most 8 choices, and a non-heavy
    // site at most 4. No HH and m<=14 give total counts <=8^7*4^7=2^35.
    // Coefficients of squares/crosses are bounded by 2^70. Their integer
    // order factors and at most seven incoming slopes keep every signed
    // 128-bit intermediate below 2^86 in absolute value. Prefix counts fit
    // signed 64 bits. The literal suite has at most 16 vertices per tree.
    Automaton automaton;
    Prefix empty(0,0,int(automaton.masks.size()));
    empty.counts[0][0]=1;
    std::vector<int> leaves;
    int models=0;
    Count subsets=0;
    literal_suite(empty,automaton,leaves,0,models,subsets);
    std::cout<<"Reachable fort states "<<automaton.masks.size()<<"; direct models "
             <<models<<"; direct subsets "<<subsets<<std::endl;
    std::vector<Exponents> exponents;
    for (int h=0; h<=(limit+1)/2; ++h) exponents.emplace_back(h);
    std::string word;
    std::vector<Totals> totals(limit+1);
    enumerate(limit,word,empty,automaton,exponents,totals);
    // Oriented word counts and their palindromes give an independent
    // reversal-orbit count by Burnside. L_0=1, L_1=3.
    std::vector<Count> words(limit+2);
    words[0]=1;
    words[1]=3;
    for (int j=2; j<=limit; ++j) words[j]=2*(words[j-1]+words[j-2]);
    std::cout<<"length classes coefficients positive"<<std::endl;
    for (int m=1; m<=limit; ++m) {
        Count palindromes=m%2 ? words[(m+1)/2] : 2*words[m/2-1];
        if (Count(totals[m].words)!=(words[m]+palindromes)/2)
            throw std::runtime_error("reversal class totals differ");
        std::cout<<m<<" "<<totals[m].words<<" "<<totals[m].tested
                 <<" "<<totals[m].positive<<std::endl;
    }
}

(ns day10
  (:require
    [clojure.string :as str]
    [clojure.math.combinatorics :as combo]))

(defn parse-button [cell]
  (let [len     (count cell)
        body    (subs cell 1 (dec len))
        numbers (str/split body #",")]
    (mapv parse-long numbers)))

(defn parse-lights [cell]
  (let [len  (count cell)
        body (subs cell 1 (dec len))]
    (set
      (for [[x ch] (map-indexed vector body)
            :when  (= ch \#)]
        x))))

(defn parse-joltages [cell]
  (let [len  (count cell)
        body (subs cell 1 (dec len))]
    (mapv parse-long (str/split body #","))))

(defn parse-line [line]
  (let [cells    (str/split line #" ")
        lights   (parse-lights (first cells))
        joltages (parse-joltages (last cells))
        buttons  (mapv parse-button (subvec cells 1 (dec (count cells))))]
    [lights buttons joltages]))

(defn parse [input]
  (->>
    input
    str/trim
    str/split-lines
    (mapv parse-line)))

(def sample (parse "[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}"))
(def input (parse (slurp "../input/day10.txt")))

(defn press [buttons]
  (->>
    buttons
    flatten
    (group-by identity)
    (filter (fn [[_ v]] (odd? (count v))))
    (map key)
    set))

(defn solve1 [[lights buttons joltages]]
  (->>
    buttons
    combo/subsets ; smallest to largest => first is ok
    (filter (fn [x] (= (press x) lights)))
    first))

(defn part1 [machines]
  (->>
    machines
    (map solve1)
    (map count)
    (apply +)))

(part1 sample)
(println (part1 input))

(defn press-joltage [joltages button]
  (let [new-joltages (reduce #(update %1 %2 dec) joltages button)]
    (if (some neg? new-joltages)
      nil
      new-joltages)))

(defn press-joltages [joltages buttons]
  (reduce (fn [j b]
            (or (press-joltage j b)
              (reduced nil)))
    joltages
    buttons))

(def solve2-new
  (memoize
    (fn [all-subsets joltage]
      (if (every? zero? joltage) 0
        (let [mask       (set (for [[i x] (map-indexed vector joltage)
                                    :when (odd? x)]
                                i))
              candidates (filter #(= (:mask %) mask) all-subsets)]
          (when-let [vals
                     (not-empty
                       (for [{:keys [buts cost]} candidates
                             :let                [j (press-joltages joltage buts)]
                             :when               j
                             :let                [j (mapv #(quot % 2) j)]
                             :let                [res (solve2-new all-subsets j)]
                             :when               res]
                         
                         (+ cost (* 2 res))))]
            (apply min vals)
            ))))))

(defn solve2 [[_ buttons joltage]]
  (let [buts (for [buts (combo/subsets buttons)]
               {:buts buts
                :mask (press buts)
                :cost (count buts)})]
    ;; (println "Evaluating" joltage)
    (solve2-new buts joltage)))

(defn part2 [machines]
  (->>
    machines
    (map solve2)
    (apply +)
    ))

(part2 sample)
(time (println (part2 input)))


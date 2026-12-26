## Objective
Display a ranked list of movies based off of how similar their genre content is to the user's genre preferences

## Mathematical Concepts
- Euclidean Norm
- Dot Product
- Unit Vector
- Cosine Similarity

## Implementation Approach
- Creates a dictionary of movie names to a vector of their features
- Takes three input features to build user preference vector
- Calculates the cosine similarity between the user preference vector and each movie features vector
  - Cosine Similarity is calculated by doing the dot product between each unit vector
    - Unit vector is calculated by doing the vector divided by the euclidean norm
- Sort the movies based off of their cosine similarity descending 
- Output sorted list

## Example Output
```
Movie Recommendations
1. Movie K - 0.9859626357319957
2. Movie E - 0.9797958971132713
3. Movie H - 0.96684262087116
4. Movie J - 0.9638710775494731
5. Movie N - 0.8857276089226203
6. Movie G - 0.8795296212349928
7. Movie F - 0.8331158001306481
8. Movie D - 0.8268106308031118
9. Movie M - 0.7930228470911329
10. Movie O - 0.7911378727025459
11. Movie B - 0.7645528515426074
12. Movie L - 0.7570508510931303
13. Movie C - 0.7470873676376285
14. Movie A - 0.6375767130633383
15. Movie I - 0.6285761451699762
```

## Additional Knowledge

### Character Function
Converts ascii value into its corresponding character
```
chr(x)
```

### Map Function
Applies a function to each element in an iterable
```
map(function, list)
```

### Lambda Function
A small anonymous function used to pass simple logic to another function
```
function = lambda argument: expression
```